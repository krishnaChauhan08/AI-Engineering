import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
        raise ValueError("API key not found")

client = Groq(api_key = my_api_key)

model = "llama-3.3-70b-versatile"
role = "user"
# 3 prompt
prompt1 = "Hi!"
prompt2 = "Explain time travel in deatil"
prompt3 = "Write a 1000 words essay on machine learning"

prompts = [prompt1, prompt2, prompt3]
for prompt in prompts :
        message = {
        "role": role,
        "content" : prompt
        }
        messages = [message]
        response =  client.chat.completions.create(model = model, messages = messages , max_tokens = 50)
        usage = response.usage
        print(f"Prompt: {prompt} --> your token: {usage.prompt_tokens} completion token :{usage.completion_tokens} total token: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")


# Prompt: Hi! --> your token: 37 completion token :23 total token: 60 
# Prompt: Explain time travel in deatil --> your token: 43 completion token :1058 total token: 1101 
# Prompt: Write a 1000 words essay on machine learning --> your token: 45 completion token :1340 total token: 1385 

# max_tokens = 50
# Prompt: Hi! --> your token: 37 completion token :24 total token: 61 Finish Reason: stop
# Prompt: Explain time travel in deatil --> your token: 43 completion token :50 total token: 93 Finish Reason: length
# Prompt: Write a 1000 words essay on machine learning --> your token: 45 completion token :50 total token: 95 Finish Reason: length
