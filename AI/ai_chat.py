from pyexpat.errors import messages

from openai import OpenAI


API_KEY = "sk-d9179d39f4eb465b93c2e2f0de50f947"
def AI_chat(count):
    """

    :param count: 最多可以支持count轮对话，超过后可能导致上下文太长出现截断，需要重新开始对话
    :return:
    """
    client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")
    messages = [{"role": "system", "content": "你是一个智能助手，用简洁的语言回答用户问题。"}]

    while count:
        user_input = input("请输入您的问题（输入'退出'结束对话）：")
        if user_input.lower() == '退出':
            print("对话结束。")
            return

        messages.append({"role": "user", "content": user_input})
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            stream=False
        )

        assistant_reply = response.choices[0].message.content
        print(f"助手: {assistant_reply}")
        messages.append({"role": "assistant", "content": assistant_reply})
        count -= 1

    print("当前上下文信息太多，可能出现问题，请重新开始对话。")
    return

if __name__ == "__main__":
    AI_chat(3)