# 测试指南 - 智能菜谱调整 Agent

本指南将一步步教你如何测试这个 API 服务。

## 📋 测试前准备

### 步骤 1: 确认依赖已安装

```bash
cd /Users/zhangbowei/AI_Agent
pip install -r requirements.txt
```

### 步骤 2: 设置 Gemini API 密钥

**方法 1: 临时设置（当前终端会话有效）**

```bash
export GEMINI_API_KEY="你的_Gemini_API_密钥"
```

**方法 2: 永久设置（推荐）**

编辑你的 shell 配置文件（如 `~/.zshrc` 或 `~/.bash_profile`）：

```bash
echo 'export GEMINI_API_KEY="你的_Gemini_API_密钥"' >> ~/.zshrc
source ~/.zshrc
```

**方法 3: 使用 .env 文件**

创建 `.env` 文件：

```bash
echo "GEMINI_API_KEY=你的_Gemini_API_密钥" > .env
```

然后修改 `main.py` 添加 dotenv 支持（可选）。

### 步骤 3: 验证 API 密钥已设置

```bash
echo $GEMINI_API_KEY
```

如果输出为空，说明没有设置成功。

---

## 🚀 启动服务

### 步骤 4: 启动 FastAPI 服务

在项目目录下运行：

```bash
python main.py
```

你应该看到类似以下的输出：

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [xxxxx]
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**⚠️ 注意**: 保持这个终端窗口打开，服务会一直运行。

---

## 🧪 测试方法

### 方法 1: 使用浏览器测试（最简单）

#### 测试 1.1: 访问根路径

打开浏览器，访问：

```
http://localhost:8000/
```

应该看到：

```json
{
  "service": "智能菜谱调整 Agent",
  "version": "1.0.0",
  "status": "运行中"
}
```

#### 测试 1.2: 访问健康检查

访问：

```
http://localhost:8000/health
```

应该看到：

```json
{
  "status": "healthy"
}
```

#### 测试 1.3: 使用 Swagger UI（推荐）

访问：

```
http://localhost:8000/docs
```

这是 FastAPI 自动生成的交互式 API 文档。你可以：

1. 点击 `/adjust_recipe` 接口
2. 点击 "Try it out"
3. 在请求体中输入测试数据：

```json
{
  "original_recipe": "红烧肉\n食材：五花肉500g，生抽2勺，老抽1勺，冰糖30g\n步骤：1. 五花肉切块焯水 2. 热锅下油炒糖色 3. 加入肉块翻炒 4. 加入调料和适量水 5. 小火炖煮40分钟",
  "modification_request": "请减少盐分，并增加一些蔬菜"
}
```

4. 点击 "Execute"
5. 查看响应结果

---

### 方法 2: 使用 curl 命令测试

打开**新的终端窗口**（保持服务在第一个终端运行）。

#### 测试 2.1: 测试根路径

```bash
curl http://localhost:8000/
```

#### 测试 2.2: 测试健康检查

```bash
curl http://localhost:8000/health
```

#### 测试 2.3: 测试菜谱调整接口

```bash
curl -X POST "http://localhost:8000/adjust_recipe" \
  -H "Content-Type: application/json" \
  -d '{
    "original_recipe": "红烧肉\n食材：五花肉500g，生抽2勺，老抽1勺，冰糖30g\n步骤：1. 五花肉切块焯水 2. 热锅下油炒糖色 3. 加入肉块翻炒 4. 加入调料和适量水 5. 小火炖煮40分钟",
    "modification_request": "请减少盐分，并增加一些蔬菜"
  }'
```

---

### 方法 3: 使用 Python 测试脚本（最全面）

#### 步骤 1: 安装 requests 库（如果还没有）

```bash
pip install requests
```

#### 步骤 2: 运行测试脚本

```bash
python test_api.py
```

这个脚本会自动运行多个测试用例，包括：

- ✅ 根路径测试
- ✅ 健康检查测试
- ✅ 菜谱调整功能测试
- ✅ 输入验证测试

---

## 📝 测试用例示例

### 测试用例 1: 基本功能测试

**请求：**

```json
{
  "original_recipe": "红烧肉\n食材：五花肉500g，生抽2勺，老抽1勺，冰糖30g\n步骤：1. 五花肉切块焯水 2. 热锅下油炒糖色 3. 加入肉块翻炒 4. 加入调料和适量水 5. 小火炖煮40分钟",
  "modification_request": "请减少盐分，并增加一些蔬菜"
}
```

**预期结果：** 返回调整后的菜谱，包含减少盐分和添加蔬菜的修改。

---

### 测试用例 2: 素食转换

**请求：**

```json
{
  "original_recipe": "红烧肉\n食材：五花肉500g，生抽2勺，老抽1勺，冰糖30g",
  "modification_request": "改为素食版本，用豆腐代替肉"
}
```

**预期结果：** 返回素食版本的菜谱。

---

### 测试用例 3: 输入验证测试

**请求：**

```json
{
  "original_recipe": "",
  "modification_request": "减少盐分"
}
```

**预期结果：** 返回 400 错误，提示"原始菜谱不能为空"。

---

## 🔍 常见问题排查

### 问题 1: 服务启动失败

**错误信息：** `EnvironmentError: 请设置环境变量 GEMINI_API_KEY`

**解决方法：**

```bash
export GEMINI_API_KEY="你的密钥"
```

### 问题 2: 端口被占用

**错误信息：** `Address already in use`

**解决方法：**

- 修改端口：`PORT=8001 python main.py`
- 或关闭占用 8000 端口的程序

### 问题 3: API 调用失败

**错误信息：** `AI 服务暂时不可用`

**可能原因：**

- API 密钥无效
- 网络连接问题
- API 配额用完

**解决方法：** 检查 API 密钥是否正确，确认网络连接正常。

---

## ✅ 测试检查清单

- [ ] 依赖已安装
- [ ] API 密钥已设置
- [ ] 服务成功启动
- [ ] 根路径 `/` 可访问
- [ ] 健康检查 `/health` 正常
- [ ] Swagger UI `/docs` 可访问
- [ ] 菜谱调整接口正常工作
- [ ] 输入验证正常工作
- [ ] 错误处理正常

---

## 🎉 测试完成

如果所有测试都通过，恭喜你！你的智能菜谱调整 Agent 已经可以正常工作了！

现在你可以：

- 集成到前端应用
- 部署到服务器
- 添加更多功能

祝你使用愉快！🚀
