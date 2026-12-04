from anthropic import Anthropic
client = Anthropic()
model = "claude-haiku-4-5"




def chat(messages, system='', temperature=1.0, max_tokens=1000, stop_sequences=None):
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