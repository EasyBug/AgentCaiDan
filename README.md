# 智能菜谱调整 Agent

基于 FastAPI 和 Google Gemini 2.5 Flash 的智能菜谱调整服务。

## 功能特性

- 接收原始菜谱和用户调整要求
- 使用 AI 智能分析并调整菜谱
- 返回修改后的完整菜谱

## 安装依赖

```bash
pip install -r requirements.txt
```

## 环境配置

设置环境变量 `GEMINI_API_KEY`：

```bash
# macOS/Linux
export GEMINI_API_KEY="你的_Gemini_API_密钥"

# Windows
set GEMINI_API_KEY=你的_Gemini_API_密钥
```

或者创建 `.env` 文件（需要安装 python-dotenv）：

```
GEMINI_API_KEY=你的_Gemini_API_密钥
```

## 运行服务

```bash
python main.py
```

服务将在 `http://localhost:8000` 启动。

## API 文档

启动服务后，访问以下地址查看自动生成的 API 文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 接口

### POST /adjust_recipe

调整菜谱接口。

**请求体：**

```json
{
  "original_recipe": "原始菜谱内容",
  "modification_request": "用户的调整要求"
}
```

**响应：**

```json
{
  "adjusted_recipe": "调整后的菜谱内容"
}
```

**示例：**

```bash
curl -X POST "http://localhost:8000/adjust_recipe" \
  -H "Content-Type: application/json" \
  -d '{
    "original_recipe": "红烧肉\n食材：五花肉500g，生抽2勺，老抽1勺，冰糖30g",
    "modification_request": "请减少盐分，并增加一些蔬菜"
  }'
```

## 健康检查

- GET `/` - 服务信息
- GET `/health` - 健康检查
