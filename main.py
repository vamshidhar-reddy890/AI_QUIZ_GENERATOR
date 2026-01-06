from flask import Flask, render_template, request
from dotenv import load_dotenv
import os
from google import genai
import json 
load_dotenv()
app = Flask(__name__)   
client = genai.Client(api_key=os.getenv("api_key"))
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        topic = request.form['topic']
        prompt = f'''
        Create 5 multiple choice questions on {topic}.
        Provide the output in the following JSON format:
        [
            {{
                "question":"",
                "options":["", "", "", ""],
                "answer":""
            }}
        ]
        '''
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
            )
        quiz_data = json.loads(response.text)
        return render_template('quiz.html', quiz=quiz_data)
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    score = 0 
    total = 0
    for key in request.form:
        if key.startswith("q"):
            user_answer = request.form.get(key)
            correct_answer = request.form.get(f"ans_{key}")
            total += 1
            if user_answer == correct_answer:
                score += 1
    return render_template('result.html', score=score, total=total)

if __name__ == '__main__':
    app.run(debug=True)