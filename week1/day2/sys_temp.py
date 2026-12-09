import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq 

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Api key kaha hai bhai")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"
role="user"
prompt="suggest one name for my clothing company"

message_system={
    "role": "system",
    "content": "you are a brand manager who suggests name for my clothing company, name should be in one word "
}
# // message is the dictionary we need to create and a llm takes a list of messages not only one so we need to create a list of these message called as messages .
# //message me role aur content hota hai 
message={
    "role": role,
    "content": prompt
}
messages=[message_system, message]

response = client.chat.completions.create(model = model, messages = messages, temperature = 2)

# print (response)
print("#################")
answer = response.choices[0].message.content
print(answer)