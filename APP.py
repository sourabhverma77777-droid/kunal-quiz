from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "question": "Kunal ki kitni bandi hai?",
        "options": ["riya", "sakshi", "rashi", "hina"],
        "answer": "riya"
    },
    {
        "question": "kunal ki real GF kon hai?",
        "options": ["riya", "sakshi", "rashi", "hina"],
        "answer": "riya"
    },
    {
        "question": "kunal kisko dhoka de raha hai?",
        "options": ["riya", "sakshi", "rashi", "hina"],
        "answer": "rashi"
    },
    {
        "question": "kunal ka ye sara baat kon achhe se janta hai?",
        "options": ["tarun", "sahil", "sourabh", "ekant"],
         "answer": "sourabh"
    },
    {
        "question": "kunal bada hoke kya banega?",
        "options": ["JEE topper", "Gamer", "chodu", "chutiya"],
        "answer": "chodu"
    },
    {
        "question": "kunal kaisa insaan hai?",
        "options": ["achha", "ganduu", "bura", "jhatu"],
        "answer": "ganduu"
    },
    {
        "question": "kunal ka sachha or achha bhai kon hai?",
        "options": ["sourabh", "sahil", "tarun", "shlok"],
        "answer": "sourabh"
    },
    {
        "question": "kunal ke pas konsi gadi hai?",
        "options": ["S1000RR", "ZX10R", "hayabhosda", "scuty"],
        "answer": "scuty"
    },
    {
        "question": "kunal kiski marne ki sochta hai?",
        "options": ["shlok", "tarun", "sahil", "khud ki"],
        "answer": "tarun"
    },
    {
        "question": "kunal kya khana pasand karta hai?",
        "options": ["pizza", "chusta", "rotisabzi", "L"],
        "answer": "chusta"
    }
]

@app.route('/', methods=['GET', 'POST'])
def index():
    score = 0
    result = None
    if request.method == 'POST':
        for i, q in enumerate(questions):
            user_answer = request.form.get(f'q{i}')
            if user_answer == q['answer']:
                score += 1
        result = f"Tera score: {score}/{len(questions)}"
    return render_template('index.html', questions=questions, result=result)

if __name__ == '__main__':
    app.run(debug=True)
