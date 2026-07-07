from openai import OpenAI
import os
client = OpenAI(
api_key = os.getenv("OPENAI_API_KEY")
)
response=client.responses.create(
model="gpt-5.4",
input="python code for 6 times 6",
store=True,
)
print(response.output_text)
with open("python-code12042026.py", "w") as file:
    file.write(response.output_text) 
%run ./python-code12042026.py