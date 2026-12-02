from dotenv import load_dotenv
load_dotenv()

from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-6"


# message = client.messages.create(
#     model=model,
#     max_tokens=1000,
#     messages=[
#         {
#             "role": "user",
#             "content": "What is quantum computing? Answer in one sentence"
#         }
#     ]
# )

def chat(messages, system='', temperature=1.0, max_tokens=200, stop_sequences=None):
    params = {
        'model':model,
        'messages':messages,
        'max_tokens':max_tokens,
    }

    if system:
        params['system'] = system
    if stop_sequences:
        params['stop_sequences'] = stop_sequences
    result = client.messages.create(**params)
    return result.content[0].text

messages = []


prompt = "Generate three different sample AWS CLI commands. Each should be very short."

def add_user_message(messages, prompt):
    messages.append({
        'role': 'user',
        'content': prompt
    })

def add_assistant_message(messages, prompt):
    messages.append({
        'role': 'assistant',
        'content': prompt
    })


add_user_message(messages, prompt)
# add_assistant_message(messages, '```')

text = chat(messages)
text.strip()
print(text)