# TechPath Navigator Backend

## Overview
TechPath Navigator is a Flask-based backend application designed to support a personal guide for users pursuing a career in technology. The application includes features for user profile management, roadmap generation, and an interactive chatbot powered by the Gemini API.

## Project Structure
```
techpath-navigator-backend/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── chatbot.py
│   └── utils.py
├── requirements.txt
├── config.py
├── run.py
└── README.md
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd techpath-navigator-backend
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration
Before running the application, ensure that you have configured the necessary environment variables and API keys in `config.py`. This includes your Gemini API key and any other relevant settings.

## Running the Application
To start the Flask application, run the following command:
```bash
python run.py
```
The application will be accessible at `http://127.0.0.1:5000`.

## API Endpoints
- **User Profile Management**
  - `POST /api/profile`: Create or update user profile.
  
- **Roadmap Generation**
  - `POST /api/roadmap`: Generate a personalized roadmap based on user input.

- **Chatbot Interaction**
  - `POST /api/chat`: Send a message to the chatbot and receive a response.

## Chatbot Integration
The chatbot is powered by the Gemini API, allowing users to ask questions and receive intelligent responses. Ensure that you have the necessary API access and credentials configured in `config.py`.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.