from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

@app.route('/getLLMAnswer', methods=['POST'])
def get_answer():
    data = request.json
    summary = summarizer(data['query'])[0]['summary_text']
    return jsonify({'requestId': data['requestId'], 'answer': summary})

if __name__ == "__main__":
    app.run(port=8000)