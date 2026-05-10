import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = os.getenv("BASE_URL", "https://api.deepseek.com/v1")
MODEL = os.getenv("MODEL", "deepseek-chat")

def call_llm(messages):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.7
    }
    try:
        response = requests.post(
            f"{BASE_URL}/chat/completions",
            headers=headers,
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"调用API出错: {e}"

def save_history(history, filename="history.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)
    print(f"对话已保存到 {filename}")

def load_history(filename="history.json"):
    if not os.path.exists(filename):
        return []
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    print("🤖 MiniLLM-CLI - 大模型命令行助手")
    print("命令: quit 退出, save 保存, load 加载, clear 清空")
    
    history = []
    if os.path.exists("history.json"):
        choice = input("发现历史对话文件，是否加载？(y/n): ").lower()
        if choice == 'y':
            history = load_history()
            print(f"已加载 {len(history)} 条对话记录")
    
    while True:
        user_input = input("\n你: ").strip()
        if user_input.lower() == "quit":
            save_choice = input("是否保存当前对话？(y/n): ").lower()
            if save_choice == 'y':
                save_history(history)
            print("再见！")
            break
        elif user_input.lower() == "save":
            save_history(history)
            continue
        elif user_input.lower() == "load":
            history = load_history()
            print("加载完成")
            continue
        elif user_input.lower() == "clear":
            history = []
            print("历史已清空")
            continue
        
        history.append({"role": "user", "content": user_input})
        print("🤖 AI 思考中...")
        reply = call_llm(history)
        print(f"AI: {reply}")
        history.append({"role": "assistant", "content": reply})

if __name__ == "__main__":
    if not API_KEY:
        print("错误：未找到 DEEPSEEK_API_KEY，请检查 .env 文件")
    else:
        main()