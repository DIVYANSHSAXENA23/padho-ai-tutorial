import json
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client=Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"
role="user"
from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    email: str
    issue: str

schema=Ticket.model_json_schema()
response_format={
    "type":"json_object"
}
system_prompt=f"""
extract the personal information from the ticket strictly based on this schema and give me a json output {schema}
"""
message_system={
    "role": "system",
    "content": system_prompt
}
text="hello my name is dizzy . i have an iphone which is not working at all. my adress is delhi. my email is abc@gmail.com. my contact no is 82314"
prompt=f"""
this is a customer ticket .please extract the personal information for this.{text}
"""
message={"role": role, "content": prompt}
messages=[message_system,message]

response=client.chat.completions.create(model=model, messages=messages,response_format=response_format)


answer = response.choices[0].message.content

formatted_json = json.dumps(json.loads(answer), indent=4)

print(formatted_json)

raw_json=formatted_json
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)
print(ticket.email)
print(ticket.issue)

