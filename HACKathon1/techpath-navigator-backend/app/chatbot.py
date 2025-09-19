from flask import Blueprint, request, jsonify
import requests

chatbot_bp = Blueprint('chatbot', __name__)

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400

    # Call the Gemini API (replace 'YOUR_GEMINI_API_URL' and 'YOUR_API_KEY' with actual values)
    response = requests.post(
        'YOUR_GEMINI_API_URL',
        headers={'Authorization': 'Bearer YOUR_API_KEY'},
        json={'input': user_message}
    )

    if response.status_code != 200:
        return jsonify({'error': 'Error communicating with the chatbot service'}), 500

    chatbot_response = response.json().get('response', 'Sorry, I did not understand that.')

    return jsonify({'response': chatbot_response})