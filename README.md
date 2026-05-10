# MiniLLM-CLI

命令行大模型对话助手，支持多轮对话、保存历史。

## 快速开始
1. 安装依赖：`pip install -r requirements.txt`
2. 配置 `.env`，填入你的 DeepSeek API Key
3. 运行 `python llm_chat.py`

## 命令
- quit：退出（会询问保存）
- save：保存当前对话
- load：加载上次对话
- clear：清空当前历史