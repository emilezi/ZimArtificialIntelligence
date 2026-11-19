from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key="")

@app.route('/', methods=["POST","GET"])
def index():
    if request.method == 'POST':
        user_message = request.form.get('q')
        return render_template('index.html', content=user_message)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": user_message}]
        )
        reply = response.choices[0.0].message.content if hasattr(response.choices[0], 'message') else \
            response.choices[0]['message']['content']
    return render_template('index.html', content="Bienvenue, que puis-je faire pour vous ?")

if __name__ == "__main__":
  app.run(host='0.0.0.0', port=5000,debug=True)
          
