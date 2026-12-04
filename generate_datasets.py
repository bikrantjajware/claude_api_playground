from dotenv import load_dotenv
load_dotenv()
import json
from utils import chat, add_assistant_message, add_user_message


def generate_dataset():
    prompt = """
        Generate an evaluation dataset for a prompt evaluation. The dataset will be used to evaluate prompts that generate Python, JSON, or Regex specifically for AWS-related tasks. Generate an array of JSON objects, each representing task that requires Python, JSON, or a Regex to complete.

        Example output:
        ```json
        [
            {
                "task": "Description of task",
                "format": "json"/"python"/"regex",
                "solution_criteria": ""
            },
        ...additional
        ]
        ```

        * Focus on tasks that can be solved by writing a single Python function, a single JSON object, or a single regex
        * Focus on tasks that do not require writing much code

        Please generate 3 objects.
        """
    messages = []
    add_user_message(messages, prompt)
    add_assistant_message(messages, '```json')
    text = chat(messages, stop_sequences=['```'])
    print(text)
    return json.loads(text)


dataset = generate_dataset()


with open('dataset.json','w') as ds:
    json.dump(dataset, ds, indent=2)
