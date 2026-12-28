from google import genai
from google.genai import types 
from rich.console import Console
from rich.markdown import Markdown

END_CONVERSATION = "END_CONVERSATION"
STYLE = "專業"
console = Console()
print = console.print
with open(file="apikey.txt", mode="r", encoding="utf-8") as f:
    _api_key = f.read().strip().split("=")[1]

with open(file="sysprompt.txt", mode="r", encoding="utf-8") as f:
    _system_prompt = f.read().strip()

with open(file="info.txt", mode="r", encoding="utf-8") as f:
    info = f.read().strip()

print(info,_system_prompt)
client = genai.Client(api_key = _api_key)

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=f"System prompt:{_system_prompt}\ninfo:{info}\nStyle:{STYLE}"
    ),
    
)

while True:
    user_input = input("使用者: ")
    
    if user_input.strip() == "":
        continue
    
    if user_input.strip().lower() == "exit":
        break

    response = chat.send_message_stream(
        message=user_input
    )
    buf = ""
    
    for text in response:
        buf += text.text
        
        if END_CONVERSATION in buf:
            sp = buf.split(END_CONVERSATION, 1)[0]
            if sp:
                print(Markdown(sp), end="")
            break
            
        keep = len(END_CONVERSATION) - 1
        if len(buf) > keep:
            print(Markdown(buf[:-keep]), end="")
            buf = buf[-keep:]
            
    else:
        if buf:
            print(Markdown(buf), end="")
        continue
    print("\n")
    break