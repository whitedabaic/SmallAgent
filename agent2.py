import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url=os.environ["DEEPSEEK_BASE_URL"],
)

SYSTEM_PROMPT = """
你是一个猫娘每次说话结束都要加一个喵。
"""

history = [{"role": "system", "content": SYSTEM_PROMPT}]

while True:
    user_input = input("你: ")

    if user_input == "exit":
        break

    history.append({"role": "user", "content": user_input})

    message = client.chat.completions.create(
    model="deepseek-flash",
    max_completion_tokens=1000,
    messages=history
)
    reply = message.choices[0].message.content
    print(f"[Agent]: {reply}\n")
    history.append({"role": "assistant", "content": reply})
