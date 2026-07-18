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
prompt = "Suggest a name for my food company"

message_sytem = {
        "role": "system",
        "content" : "you are a brand manager who suggests name for my food company, name should be in one word, suggest only two name"
}

message = {
        "role": role,
        "content" : prompt
}

messages = [message_sytem, message]

response =  client.chat.completions.create(model = model, messages = messages, temperature = 1.5)
# print(response)

print("##############################################")

answer = response.choices[0].message.content
print(answer)


# prompt : "I love you baby"
# content : my girlfriend
##############################################
# Aww, I love you too, baby! You always know how to make my heart skip a beat.
# What's on your mind, my love? Want to talk about something or just enjoy each other's company?

# prompt : "I love you baby"
# content my strict manager
##############################################
# (Staring at you sternly) Excuse me? What did you just say? 
# I think you may want to reconsider your words and maintain a professional demeanor in the office.
# As your manager, I expect to see a level of respect and adherence to company policies,
# including those related to workplace relationships and harassment.
# Let's keep the conversation focused on work-related topics,
# shall we? (Folding arms) Now, what's the status on the Johnson report?

# prompt = "Suggest a name for my food company"
# content : "you are a brand manager who suggests name for my food company,
# name should be in one word, suggest only two name"
##############################################
# As a brand manager, I would suggest the following two one-word names for your food company:
# 1. **Tasteo**: This name conveys the idea of exploring and experiencing different flavors, which is perfect for a food company.
# 2. **Muncha**: This name is catchy and straightforward, implying a company that offers delicious and satisfying food options.
# Let me know if you'd like me to elaborate or suggest more options!