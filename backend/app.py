from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import string
import nltk
from nltk.corpus import stopwords

# Download stopwords
nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = text.lower()
    text = ''.join([c for c in text if c not in string.punctuation])
    text = ' '.join([word for word in text.split() if word not in stop_words])
    return text

app = Flask(__name__)
CORS(app)

# Load model
with open('spam_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Load vectorizer
with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)


@app.route('/')
def home():
    return "Server is running!"


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    if not data or 'message' not in data:
        return jsonify({'error': 'No message provided'})

    cleaned = clean_text(data['message'])

    transformed = vectorizer.transform([cleaned])

    prediction = model.predict(transformed)[0]
    probability = model.predict_proba(transformed)[0]

    confidence = round(max(probability) * 100, 2)

    result = "Spam" if prediction == 1 else "Not Spam"

    return jsonify({
        'prediction': result,
        'confidence': confidence
    })


if __name__ == '__main__':
    app.run(debug=True)