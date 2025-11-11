# Zeabur 部署指南

本指南将帮助你将智能菜谱调整 Agent 部署到 Zeabur 平台。

## 📋 部署前准备

### 1. 确保代码已推送到 GitHub

```bash
# 初始化 Git 仓库（如果还没有）
git init

# 添加所有文件
git add .

# 提交代码
git commit -m "Initial commit: 智能菜谱调整 Agent"

# 在 GitHub 上创建新仓库，然后推送
git remote add origin https://github.com/你的用户名/你的仓库名.git
git branch -M main
git push -u origin main
```

### 2. 准备环境变量

你需要准备以下环境变量：
- `GEMINI_API_KEY`: 你的 Gemini API 密钥（必需）

---

## 🚀 部署步骤

### 步骤 1: 创建 Zeabur 账户

1. 访问 [Zeabur 官网](https://zeabur.com/)
2. 使用 GitHub 账户登录（推荐）或邮箱注册

### 步骤 2: 创建新项目

1. 登录后，点击右上角的 **"创建项目"** 或 **"New Project"**
2. 输入项目名称，例如：`recipe-agent`
3. 选择服务器区域（建议选择离用户较近的地区）

### 步骤 3: 从 GitHub 部署

1. 在项目页面，点击 **"添加服务"** 或 **"Add Service"**
2. 选择 **"从 GitHub 仓库部署"** 或 **"Deploy from GitHub"**
3. 如果首次使用，需要授权 Zeabur 访问你的 GitHub 账户
4. 选择存储代码的 GitHub 仓库
5. Zeabur 会自动检测到这是一个 Python/FastAPI 项目
6. 点击 **"部署"** 或 **"Deploy"**

### 步骤 4: 配置环境变量

1. 在服务页面，找到 **"环境变量"** 或 **"Environment Variables"** 选项卡
2. 点击 **"添加环境变量"** 或 **"Add Environment Variable"**
3. 添加以下环境变量：

| 变量名 | 值 | 说明 |
|--------|-----|------|
| `GEMINI_API_KEY` | 你的 Gemini API 密钥 | **必需**，用于调用 Gemini API |
| `PORT` | 自动设置 | Zeabur 会自动设置，无需手动配置 |

4. 保存环境变量后，服务会自动重新部署

### 步骤 5: 等待部署完成

1. 在服务页面查看部署日志
2. 等待构建和部署完成（通常需要 2-5 分钟）
3. 看到 "Deployed successfully" 或类似提示表示部署成功

### 步骤 6: 获取访问地址

1. 在服务页面，找到 **"网络"** 或 **"Network"** 选项卡
2. Zeabur 会自动分配一个子域名，例如：`your-service.zeabur.app`
3. 你也可以绑定自定义域名（可选）

---

## 🧪 测试部署

### 方法 1: 使用浏览器

访问你的服务地址：
```
https://your-service.zeabur.app/docs
```

应该能看到 Swagger UI 文档页面。

### 方法 2: 使用 curl

```bash
# 测试健康检查
curl https://your-service.zeabur.app/health

# 测试根路径
curl https://your-service.zeabur.app/
```

### 方法 3: 使用测试脚本

修改 `test_api.py` 中的 `BASE_URL`：

```python
BASE_URL = "https://your-service.zeabur.app"
```

然后运行：
```bash
python test_api.py
```

---

## 🔧 配置说明

### Procfile

Zeabur 使用 `Procfile` 来指定如何启动应用：

```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

### zbpack.json

如果 Zeabur 无法自动检测，可以使用 `zbpack.json` 配置文件：

```json
{
  "build": {
    "command": "pip install -r requirements.txt"
  },
  "start": {
    "command": "uvicorn main:app --host 0.0.0.0 --port $PORT"
  }
}
```

### 端口配置

Zeabur 会自动设置 `PORT` 环境变量，代码中已经支持从环境变量读取端口：

```python
port = int(os.getenv("PORT", 8000))
```

---

## 📝 常见问题

### 问题 1: 部署失败 - 找不到模块

**原因**: 依赖未正确安装

**解决**: 
- 检查 `requirements.txt` 是否包含所有依赖
- 查看构建日志确认依赖安装是否成功

### 问题 2: 服务启动失败 - API Key 错误

**原因**: 环境变量未设置或设置错误

**解决**:
- 在 Zeabur 控制台检查环境变量是否正确设置
- 确保变量名是 `GEMINI_API_KEY`（区分大小写）
- 重新部署服务

### 问题 3: 无法访问服务

**原因**: 服务可能还在部署中或部署失败

**解决**:
- 检查部署日志
- 确认服务状态为 "Running"
- 检查网络配置是否正确

### 问题 4: 端口错误

**原因**: 代码中硬编码了端口

**解决**: 
- 确保使用 `$PORT` 环境变量
- 代码已经支持，无需修改

---

## 🔄 更新部署

当你修改代码后，更新部署很简单：

1. 将代码推送到 GitHub：
```bash
git add .
git commit -m "更新描述"
git push
```

2. Zeabur 会自动检测到代码更新并重新部署（如果启用了自动部署）

3. 或者手动触发重新部署：
   - 在 Zeabur 控制台点击 "Redeploy"

---

## 📊 监控和日志

### 查看日志

1. 在服务页面，点击 **"日志"** 或 **"Logs"** 选项卡
2. 可以查看实时日志和错误信息

### 监控指标

Zeabur 提供基本的监控功能：
- 请求数量
- 响应时间
- 错误率

---

## 💰 费用说明

- Zeabur 提供免费额度
- 超出免费额度后按使用量计费
- 查看 [Zeabur 定价页面](https://zeabur.com/pricing) 了解详情

---

## ✅ 部署检查清单

- [ ] 代码已推送到 GitHub
- [ ] 在 Zeabur 创建了项目
- [ ] 从 GitHub 仓库部署了服务
- [ ] 设置了 `GEMINI_API_KEY` 环境变量
- [ ] 部署成功完成
- [ ] 可以访问服务地址
- [ ] API 接口正常工作
- [ ] 测试了菜谱调整功能

---

## 🎉 部署完成

恭喜！你的智能菜谱调整 Agent 已经成功部署到 Zeabur！

现在你可以：
- 分享 API 地址给其他人使用
- 集成到前端应用
- 继续开发和优化功能

祝你使用愉快！🚀

