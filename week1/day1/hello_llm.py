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
prompt="do you know padho with pratyush"
# // message is the dictionary we need to create and a llm takes a list of messages not only one so we need to create a list of these message called as messages .
# //message me role aur content hota hai 
message={
    "role": role,
    "content": prompt
}
messages=[message]

response = client.chat.completions.create(model = model, messages = messages)
print (response)
print("#################")
answer = response.choices[0].message.content
print(answer)