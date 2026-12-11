from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

def add_user_message(messages,text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages,text):
    assistant_message = {"role":"assistant","content": text}
    messages.append(assistant_message)

def chat(messages):
    with client.messages.stream(
        model="claude-haiku-5-5",
        max_tokens=500,
        messages=messages,
        system="You are a senior Android Engineer. Answer in two sentences",
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
        print()
        final = stream.get_final_message()
        print(final.usage)
    return "".join(block.text for block in final.content if block.type == "text")

messages= []
while True:
    text = input("you: ")
    if(text == "quit"):
        break
    add_user_message(messages,text)
    response = chat(messages)
    add_assistant_message(messages,response)
