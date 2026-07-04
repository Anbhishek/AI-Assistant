from ollama import chat


def ask_llm(messages):

    response = chat(model="llama3.2", messages=messages)

    return response["message"]["content"]
