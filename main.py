"""
Week 1: 命令行 AI 聊天助手
============================
这是你第一个 AI 应用 —— 从终端发消息，调大模型 API，保存对话记录。

你要理解的概念：
  API Key    → 你的"门禁卡"，没有它模型不认你
  请求地址    → 模型的"门牌号"，HTTP 请求发到这里
  messages   → 你和模型的"聊天记录"，每次把历史带上模型才能记住上下文
  .env       → 存 Key 的地方，不能上传 GitHub
"""

import os
import json
import requests
from pathlib import Path

# ============================================================
# 第一部分：读取配置（为什么不能把 Key 写死在代码里？）
# ============================================================

# 从 .env 文件读取 API Key
# 好处：代码可以公开，Key 只有你自己知道
def load_config():
    # 读 .env 文件的每一行
    env_path = Path(__file__).parent / ".env"
    config = {}
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            # 跳过空行和注释
            if not line or line.startswith("#"):
                continue
            # 按 = 号拆开
            if "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()
    return config

# ============================================================
# 第二部分：保存和加载聊天记录（为什么 messages 要保存上下文？）
# ============================================================

HISTORY_FILE = Path(__file__).parent / "chat_history.json"

def load_history():
    """加载之前的聊天记录"""
    if HISTORY_FILE.exists():
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    return []

def save_history(messages):
    """保存聊天记录到文件"""
    HISTORY_FILE.write_text(
        json.dumps(messages, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

# ============================================================
# 第三部分：调用大模型 API
# ============================================================

def chat_with_ai(messages, config):
    """
    发送 messages 给大模型，返回它的回答。
    
    messages 格式：
    [
        {"role": "system", "content": "你是..."},    # 系统提示词，设定AI角色
        {"role": "user", "content": "你好"},          # 用户说的话
        {"role": "assistant", "content": "你好！"},   # AI之前的回答
        {"role": "user", "content": "今天天气怎么样"}  # 新一轮用户提问
    ]
    
    每次把完整历史发过去，模型才知道"我们刚才聊了什么"。
    """
    response = requests.post(
         url=f"{config['BASE_URL']}/chat/completions",
        headers={
            "Authorization": f"Bearer {config.get('API_KEY', '')}",
            "Content-Type": "application/json",
        },
        json={
            "model": config.get("MODEL_NAME", config.get("MODEL", "gpt-3.5-turbo")),
            "messages": messages,
        },
        timeout=30,
    )
    
    if response.status_code != 200:
        return f"❌ API 调用失败: {response.status_code}\n{response.text[:200]}"
    
    data = response.json()
    # 从返回结果中取出 AI 的回答
    return data["choices"][0]["message"]["content"]

# ============================================================
# 第四部分：主程序 —— 对话循环
# ============================================================

def main():
    print("=" * 50)
    print("🤖 AI 聊天助手 (输入 quit 退出)")
    print("=" * 50)
    
    # 1. 读取配置
    config = load_config()
    if not config.get("API_KEY"):
        print("❌ 请先创建 .env 文件，参考 .env.example")
        return
    
    # 2. 加载历史记录
    messages = load_history()
    print(f"📝 已加载 {len(messages)} 条历史记录\n")
    
    # 3. 对话循环
    while True:
        # 用户输入
        user_input = input("👤 你：").strip()
        
        if user_input.lower() in ("quit", "exit", "q"):
            print("👋 再见！")
            break
        
        if not user_input:
            continue
        
        # 把用户消息加入对话历史
        messages.append({"role": "user", "content": user_input})
        
        # 调用 AI
        print("🤖 AI：", end="", flush=True)
        reply = chat_with_ai(messages, config)
        print(reply)
        
        # 把 AI 回答加入对话历史
        messages.append({"role": "assistant", "content": reply})
        
        # 保存到文件
        save_history(messages)

if __name__ == "__main__":
    main()
