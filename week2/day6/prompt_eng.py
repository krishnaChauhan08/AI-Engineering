import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
        raise ValueError("API key kha hai bhai")

client = Groq(api_key = my_api_key)
model = "llama-3.3-70b-versatile"

def llm_ans(prompt):
        message = {
                "role":"user",
                "content": prompt
        }
        messages = [message]
        response = client.chat.completions.create(model = model, messages = messages)
        ans = response.choices[0].message.content
        return ans

bad_prompt = """
#ROLE:
You are a support assistant at a mobile/laptop company
#TASK
You have to classify the ussue in a category
#CONSTRAINT
You have to classify the issue in on of three category namely billing, technical, return
#OUTPUT FORMAT
Your anwer should be in one word only. The one word should be one of the categories given in constraints
#EXAMPLE
For instance if a user complain says he want a refund then category is a return
#FALLBACK
If the issue is unrelated to any of the categories mentioned in constraints, then the answer should be other
This is a user complaint:
My girlfriend is angry with me
Classify this
"""
print(llm_ans(bad_prompt))
# I would classify this complaint as:
# **Technical Issue/Computer Hardware Problem**
# Specifically, it falls under the category of "Device Not Functioning" or "Laptop Malfunction".

# add role :-->
# I would classify this complaint as a:
# **Hardware Issue**
# Specifically, it falls under the category of:
# * **Device Not Turning On** or **Device Failure**
# I would like to gather more information to troubleshoot the issue. 
# Can you please tell me more about the problem you're experiencing with your laptop? 
# For example, are you getting any error messages, or did it just stop working suddenly?

# add task :-->
# I would classify this issue under the category: 
# **"Hardware/Device Not Turning On"** or more broadly, **"General Hardware Issues"**.
# This classification is chosen because the user's complaint is that their laptop is not working at all, 
# which suggests a potential problem with the device's hardware or a general system failure. 
# Further troubleshooting or information may be needed to determine the root cause of the issue.

# add constraint :-->
# Based on the user's complaint, "My laptop is not working", I would classify this issue under the category of:
# **Technical**
# This is because the issue is related to the functioning of the laptop, 
# which is a technical problem rather than a billing or return-related issue.

# add output format:-->
# Technical

# add fallback :-->
# other