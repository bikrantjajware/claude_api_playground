import json
from utils import add_user_message, add_assistant_message, chat
from grader_utils import grade_by_model
from statistics import mean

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
    grade = grade_by_model(test_case, op)
    score = grade['score']
    reasoning = grade['reasoning']
    return {
        'output': op,
        'score': score,
        'test_case': test_case,
        'reasoning': reasoning
    }


def run_eval(dataset):
    results = []
    for ds in dataset:
        result = run_test_case(ds)
        results.append(result)
    avg_score = mean([ i['score'] for i in results ])
    print(f'avg score is {avg_score}')
    return results



ds = None
with open('dataset.json','r') as f:
    ds = json.load(f)

run_eval(ds)

