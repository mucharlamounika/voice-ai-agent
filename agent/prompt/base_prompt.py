def load_base_prompt():
    with open("agent/prompt/base_prompt.txt", "r", encoding="utf-8") as f:
        return f.read()
