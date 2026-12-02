import json
from utils import add_user_message, add_assistant_message, chat


def run_prompt(test_case):
    prompt = f''' Please solve the following task
    {test_case['task']}
    '''
    messages = []
    add_user_message(messages, prompt)
    return chat(messages)


def run_test_case(test_case):
    op = run_prompt(test_case)
    
    #grading
    score = 10
    return {
        'output': op,
        'score': score,
        'test_case': test_case
    }


def run_eval(dataset):
    results = []
    for ds in dataset:
        result = run_test_case(ds)
        results.append(result)
    return results



ds = None
with open('dataset.json','r') as f:
    ds = json.load(f)

run_eval(ds)
