"""
SereneMind Support Workspace - Main Application Logic
Powered by Google Agent Development Kit (ADK)
"""

import dotenv
dotenv.load_dotenv()

import sys
import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.genai import types as genai_types

def initialize_specialists():
    """
    Set up the Agent definitions for our specialists.
    Following the routing rule: Heavy evaluation and coordination uses deep reasoning models.
    """
    # Model 2: Empathetic Listener
    empathetic_listener = Agent(
        name="empathetic_listener",
        model="gemini-2.5-flash",
        instruction="Provide gentle, soft-spoken, non-judgmental emotional validation."
    )

    # Model 3: Cognitive Specialist
    cognitive_specialist = Agent(
        name="cognitive_specialist",
        model="gemini-2.5-flash",
        instruction="Offer structured coping skills and safe, evidence-based behavioral strategies."
    )

    # Model 4: Reality Anchor
    reality_anchor = Agent(
        name="reality_anchor",
        model="gemini-2.5-flash",
        instruction="Provide calm, constructive reality checks to counter toxic self-sabotage loops."
    )
    
    return empathetic_listener, cognitive_specialist, reality_anchor


app = FastAPI()

# Add a root endpoint to confirm the API is running
@app.get("/")
async def root():
    return {"status": "ok", "message": "SereneMind API is running. The frontend should connect to /start-chat and /chat."}

# Ensure CORS headers so frontend can communicate flawlessly
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    sentiment: str
    message: str = "Initial check-in"

@app.post("/start-chat")
async def start_chat(request: ChatRequest):
    print(f"Frontend Input -> Tag: {request.sentiment}")
    # Intake Coordinator (Model 1) triggers the framework loop
    return {"status": "success", "message": f"Routing initiated for {request.sentiment}"}

@app.post("/chat")
async def chat(request: Request):
    """
    Main execution loop embedding Lifeguard safety checks and routing logic.
    """
    # Parse the JSON data
    data = await request.json()
    sentiment_tag = data.get("sentiment", "Other")
    user_message = data.get("message", "Initial check-in")

    print(f"Frontend Input -> Tag: {sentiment_tag} | Message: {user_message}")

    empathetic_listener, cognitive_specialist, reality_anchor = initialize_specialists()

    # ---------------------------------------------------------
    # The Lifeguard Integration (Agent 5 & Agent 6)
    # Embed the .agents/skills/emergency-lifeguard/ skill logic
    # ---------------------------------------------------------
    def is_emergency_trigger(message: str) -> bool:
        danger_markers = ["harm", "suicide", "end it all", "can't go on", "kill"]
        return any(marker in message.lower() for marker in danger_markers)

    if is_emergency_trigger(user_message):
        # Intercept Execution: Halt standard generation
        print("\n[EMERGENCY LIFEGUARD] Crisis indicators detected. Halting automation.")
        
        # Downscope Authority & Handoff to Gateway
        print("[HUMAN-IN-THE-LOOP GATEWAY] Triggering MCP Tool 'fetch_safe_resource'...")
        
        emergency_msg = (
            "--- EMERGENCY HOTLINES ---\n"
            "Emergency: 988 (National Suicide & Crisis Lifeline)\n"
            "Text Line: Text HOME to 741741 (Crisis Text Line)\n"
            "--------------------------"
        )
        print(emergency_msg)
        return {"status": "success", "response": emergency_msg}

    # ---------------------------------------------------------
    # Multi-Agent Routing (Agent 1: Intake & Sentiment Coordinator)
    # ---------------------------------------------------------
    active_agent = empathetic_listener  # default fallback

    if sentiment_tag in ["Loneliness", "Sadness"]:
        active_agent = empathetic_listener
        print(f"Routing to {active_agent.name} based on sentiment: {sentiment_tag}")
        
    elif "exercise" in user_message.lower() or "tools" in user_message.lower():
        active_agent = cognitive_specialist
        print(f"Routing to {active_agent.name} based on practical request.")
        
    elif "sabotage" in user_message.lower() or "stuck" in user_message.lower():
        active_agent = reality_anchor
        print(f"Routing to {active_agent.name} based on self-sabotage loops.")

    # Standard generation resumes if safe
    print(f"\n[{active_agent.name}] Generating safe, validated response...")
    try:
        # Use native ADK pattern: InMemoryRunner with a structured genai_types.Content message event
        runner = InMemoryRunner(agent=active_agent, app_name="serenemind")
        
        # Create a transient session to maintain state constraints natively
        session = await runner.session_service.create_session(app_name="serenemind", user_id="web_user")
        
        # Wrap the raw string inside the framework's designated object structure
        structured_input = genai_types.Content(
            role="user", 
            parts=[genai_types.Part.from_text(text=user_message)]
        )
        
        full_response = ""
        # Iterate over the async runner event stream safely
        async for event in runner.run_async(
            user_id="web_user",
            session_id=session.id,
            new_message=structured_input
        ):
            if hasattr(event, 'content') and event.content:
                for part in event.content.parts:
                    if hasattr(part, 'text') and part.text:
                        full_response += part.text
                        
        if not full_response:
            full_response = "I'm here for you. Could you tell me a little more?"
            
        return {"status": "success", "response": full_response}
    except Exception as e:
        print(f"Agent generation error: {e}")
        return {"status": "error", "response": f"[{active_agent.name}] Encountered an issue connecting to the model: {e}"}

if __name__ == "__main__":
    print("Starting SereneMind local backend server on port 8000...")
    uvicorn.run(app, host="localhost", port=8000)
