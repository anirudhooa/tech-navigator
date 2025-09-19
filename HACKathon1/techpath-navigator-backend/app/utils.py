def validate_profile_data(data):
    """Validate the user profile data."""
    if not data.get('current_course'):
        return False, "Current course/major is required."
    if not data.get('desired_field'):
        return False, "Desired tech field is required."
    return True, ""

def format_response(message):
    """Format the response message for the chatbot."""
    return {
        "response": message
    }

def extract_interests(data):
    """Extract interests from the user data."""
    return [interest for interest in data.get('interests', []) if interest]