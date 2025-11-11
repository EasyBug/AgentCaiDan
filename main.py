import os

import google.generativeai as genai
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# 初始化 FastAPI 应用
app = FastAPI(
    title="智能菜谱调整 Agent",
    description="基于 Gemini 2.5 Flash 的智能菜谱调整服务",
    version="1.0.0"
)

# 配置 Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise EnvironmentError(
        "请设置环境变量 GEMINI_API_KEY。"
        "可以通过以下方式设置：\n"
        "  export GEMINI_API_KEY='你的密钥'\n"
        "或在 .env 文件中设置 GEMINI_API_KEY"
    )

try:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")
except Exception as e:
    raise RuntimeError(f"初始化 Gemini 模型失败: {str(e)}")

# System Prompt 用于指导 Agent 进行专业的菜谱修改
SYSTEM_PROMPT = """你是一位专业的厨师和营养师，擅长根据用户需求调整菜谱。

你的任务是：
1. 仔细分析原始菜谱的所有细节（食材、用量、步骤、烹饪时间等）
2. 理解用户的调整要求（如：减少盐分、增加蛋白质、改为素食、调整份量等）
3. 在保持菜谱完整性和可操作性的前提下，进行精准的修改
4. 确保修改后的菜谱仍然清晰、详细、易于执行
5. 如果用户的调整要求不合理或无法实现，请礼貌地说明原因并提供替代方案

请始终以专业、友好的语气回复，确保修改后的菜谱格式清晰、步骤完整。"""


# Pydantic 请求模型
class RecipeAdjustmentRequest(BaseModel):
    original_recipe: str = Field(
        ...,
        description="原始菜谱内容",
        example="红烧肉\n食材：五花肉500g，生抽2勺，老抽1勺，冰糖30g，料酒1勺，姜片3片，葱段2根\n步骤：1. 五花肉切块焯水 2. 热锅下油炒糖色 3. 加入肉块翻炒 4. 加入调料和适量水 5. 小火炖煮40分钟"
    )
    modification_request: str = Field(
        ...,
        description="用户的调整要求",
        example="请减少盐分，并增加一些蔬菜"
    )


# Pydantic 响应模型
class RecipeAdjustmentResponse(BaseModel):
    adjusted_recipe: str = Field(
        ...,
        description="调整后的菜谱内容"
    )


@app.get("/")
async def root():
    """根路径，返回服务信息"""
    return {
        "service": "智能菜谱调整 Agent",
        "version": "1.0.0",
        "status": "运行中"
    }


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "healthy"}


@app.post("/adjust_recipe", response_model=RecipeAdjustmentResponse)
async def adjust_recipe(request: RecipeAdjustmentRequest):
    """
    智能菜谱调整接口
    
    - **original_recipe**: 原始菜谱内容
    - **modification_request**: 用户的调整要求
    
    返回调整后的新菜谱
    """
    # 输入验证
    if not request.original_recipe.strip():
        raise HTTPException(
            status_code=400,
            detail="原始菜谱不能为空"
        )
    if not request.modification_request.strip():
        raise HTTPException(
            status_code=400,
            detail="调整要求不能为空"
        )
    
    try:
        # 构建完整的提示词
        prompt = f"""{SYSTEM_PROMPT}

原始菜谱：
{request.original_recipe}

用户调整要求：
{request.modification_request}

请根据以上信息，生成调整后的完整菜谱。请确保：
1. 保留菜谱的完整结构（菜名、食材清单、详细步骤）
2. 明确标注所有修改的地方
3. 保持步骤清晰、可操作
4. 如果某些调整无法实现，请说明原因并提供替代建议

调整后的菜谱："""

        # 调用 Gemini API
        response = model.generate_content(prompt)
        
        # 检查响应是否有效
        if not response:
            raise HTTPException(
                status_code=500,
                detail="API 未返回有效响应"
            )
        
        # 提取生成的文本（处理可能的异常情况）
        try:
            adjusted_recipe = response.text.strip()
        except AttributeError:
            # 如果 response 没有 text 属性，尝试其他方式获取
            if hasattr(response, 'candidates') and response.candidates:
                adjusted_recipe = response.candidates[0].content.parts[0].text.strip()
            else:
                raise HTTPException(
                    status_code=500,
                    detail="无法从 API 响应中提取内容"
                )
        
        if not adjusted_recipe:
            raise HTTPException(
                status_code=500,
                detail="模型未返回有效内容，请重试"
            )
        
        return RecipeAdjustmentResponse(adjusted_recipe=adjusted_recipe)
    
    except HTTPException:
        # 重新抛出 HTTP 异常
        raise
    except ValueError as e:
        # API 配置或参数错误
        raise HTTPException(
            status_code=400,
            detail=f"请求参数错误: {str(e)}"
        )
    except Exception as e:
        # 其他未知错误
        error_msg = str(e)
        # 如果是 API 相关错误，提供更友好的提示
        if "API" in error_msg or "api" in error_msg.lower():
            raise HTTPException(
                status_code=503,
                detail=f"AI 服务暂时不可用，请稍后重试: {error_msg}"
            )
        raise HTTPException(
            status_code=500,
            detail=f"处理请求时发生错误: {error_msg}"
        )


if __name__ == "__main__":
    import uvicorn
    
    # 从环境变量读取端口，默认 8000
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    # 生产环境禁用 reload，开发环境可通过环境变量控制
    reload = os.getenv("RELOAD", "false").lower() == "true"
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=reload  # 生产环境默认禁用自动重载
    )

