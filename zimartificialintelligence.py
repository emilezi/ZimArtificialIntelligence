from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key="")

@app.route('/', methods=["POST","GET"])
def index():
    if request.method == 'POST':
        user_message = request.form.get('q')
        response = client.responses.create(model="gpt-6.2-astra", input=user_message)
        return render_template('index.html', content=response.output_text)
    return render_template('index.html', content="Welcome, what can I do for you ?")

if __name__ == "__main__":
  app.run(host='0.0.0.0', port=5000,debug=True)
          
