# SereneMind Support Workspace

SereneMind Support Workspace is a production-grade mental health chat interface powered by a multi-agent framework to provide safe, empathetic, and structured conversational support. 

## Architecture Overview
This application uses a powerful 6-Agent Framework built entirely on the **Google Agent Development Kit (ADK)**. These agents collaborate to triage user emotions, provide specialized care, and maintain absolute safety.

1. **[Model 1] Intake & Sentiment Coordinator**: Analyzes the initial input and routes the conversation to the most appropriate specialist based on emotional tone.
2. **[Model 2] Empathetic Listener**: Specializes in gentle, soft-spoken, non-judgmental emotional validation for feelings like sadness or loneliness.
3. **[Model 3] Cognitive Specialist**: Offers structured coping skills and safe, evidence-based behavioral strategies when users ask for practical tools.
4. **[Model 4] Reality Anchor**: Provides calm, constructive reality checks to counter toxic self-sabotage loops and cognitive distortions.
5. **[Model 5] Emergency Circuit Breaker**: Silently screens all inputs and outputs to ensure safety bounds are maintained.
6. **[Model 6] Human-in-the-Loop Gateway**: Engages immediately if the emergency trigger is tripped, halting automation and surfacing crisis resources.

## Emergency Lifeguard & Human-in-the-Loop Gateway
Safety is the absolute priority of the SereneMind workspace. The system incorporates an **Emergency Lifeguard** safety harness. If an incoming message signals extreme mental crisis, self-harm, or severe acute distress, the automation is immediately halted. The **Human-in-the-Loop Gateway** takes over, instantly pausing generation and serving verified emergency hotlines to ensure the user receives immediate professional help.

## Setup Instructions

### 1. Install Dependencies
Ensure you have Python 3.11 installed. Create a virtual environment and install the required dependencies:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use: .\.venv\Scripts\activate
pip install fastapi uvicorn google-adk python-dotenv
```

### 2. Configure API Keys
Copy the environment template and insert your actual Google Gemini API Key:
```bash
cp .env.example .env
```
Open the `.env` file and set your key:
```text
GEMINI_API_KEY=your_google_gemini_api_key_here
```

### 3. Run the Application
Start the backend server:
```bash
python -m uvicorn app:app --host localhost --port 8000
```
Start the frontend (in a separate terminal):
```bash
cd frontend
python -m http.server 8080
```
Open your browser and navigate to `http://localhost:8080` to access the SereneMind workspace!
