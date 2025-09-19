from flask import Blueprint, request, jsonify
from .chatbot import get_chatbot_response

bp = Blueprint('routes', __name__)

@bp.route('/api/profile', methods=['POST'])
def create_profile():
    data = request.json
    # Here you would typically save the profile data to a database
    return jsonify({"message": "Profile created successfully", "data": data}), 201

@bp.route('/api/roadmap', methods=['GET'])
def generate_roadmap():
    # Logic to generate a roadmap based on user profile
    return jsonify({"message": "Roadmap generated successfully", "roadmap": "Your personalized roadmap here."}), 200

@bp.route('/api/chat', methods=['POST'])
def chat_with_ai():
    user_input = request.json.get('message')
    if not user_input:
        return jsonify({"error": "No message provided"}), 400
    
    response = get_chatbot_response(user_input)
    return jsonify({"response": response}), 200