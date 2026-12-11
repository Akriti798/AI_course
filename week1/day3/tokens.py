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

# 3 prompts
prompt1 = "hi"
prompt2 = "Explain time travel in detail"
prompt3 = "write a 1000 word essay on machine learning"

prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:
    message={
        "role": role,
        "content": prompt
}
    messages=[message]
    response = client.chat.completions.create(model = model, messages = messages, max_tokens = 5000)
    usage = response.usage
    print(f"Prompt: {prompt} --> your tokens: {usage.prompt_tokens} completion_tokens : {usage.completion_tokens} total tokens : {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")

# prompt="do you know padho with pratyush"
# // message is the dictionary we need to create and a llm takes a list of messages not only one so we need to create a list of these message called as messages .
# //message me role aur content hota hai 
# message={
#     "role": role,
#     "content": prompt
# }
# messages=[message]

# response = client.chat.completions.create(model = model, messages = messages)
# print (response)
# print("#################")
# answer = response.choices[0].message.content
# print(answer)