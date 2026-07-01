# AI 聊天助手

命令行 AI 聊天机器人，调 DeepSeek API，支持多轮对话和历史记录。

## 功能

- 终端对话，输入 `quit` 退出
- 多轮对话记忆（自动带历史上下文）
- 聊天记录保存到 `chat_history.json`
- API Key 通过 `.env` 管理，不写死在代码里

## 技术栈

- Python 3
- requests
- DeepSeek API（OpenAI 兼容格式）

## 如何运行

```bash
# 1. 安装依赖
pip install requests

# 2. 配置 API Key
cp .env.example .env
# 编辑 .env，填入你的 API_KEY

# 3. 运行
python main.py
```

## 环境变量

| 变量 | 说明 | 示例 |
|------|------|------|
| API_KEY | DeepSeek API Key | sk-xxx |
| API_BASE | API 地址 | https://api.deepseek.com/v1 |
| MODEL_NAME | 模型名称 | deepseek-v4-pro |

## 项目结构

```
├── main.py          # 主程序
├── .env             # 配置（不上传 GitHub）
├── .env.example     # 配置模板
├── chat_history.json # 聊天记录
└── README.md        # 本文件
```

## 我学到了什么

- API Key 不能写死在代码里，用 `.env` 管理
- `messages` 数组保存完整对话历史，模型才能记住上下文
- `try/except` 捕获网络错误，加重试机制
- JSON 文件做简单持久化存储

## 可以改进的

- 接入更多模型
- 做成 Web 页面
- 加入流式输出
- 换成数据库存储历史
