# Built using vibe coding — natural language as the primary development interface with Google Antigravity

import os
import time
import logging
import asyncio
from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set up logging and import guardrails (must be done after load_dotenv)
from security.guardrails import validate_input, reset_rate_limit, logger
from memory.session_store import session_store
from tools.weather_tool import get_weather
from agents.orchestrator import orchestrator_agent

# Initialize FastAPI app
app = FastAPI(
    title="AgroPilot - AI Farming Advisor",
    description="Your AI farming advisor speaking your language",
    version="1.0.0"
)

# Enable CORS for local testing and deployment
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory store for ADK runners to avoid re-initializing them per request
# Format: { session_id: InMemoryRunner }
adk_runners = {}

class ChatRequest(BaseModel):
    message: str
    session_id: str

class ChatResponse(BaseModel):
    response: str
    session_id: str
    tools_used: list
    response_time_ms: int

@app.on_event("startup")
async def startup_event():
    # Create static directory if not exists
    os.makedirs("static", exist_ok=True)
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)
    logger.info("AgroPilot backend started successfully.")

# Lazy runner initialization helper
async def get_adk_runner(session_id: str):
    from google.adk.runners import InMemoryRunner
    
    if session_id not in adk_runners:
        logger.info(f"Initializing new ADK InMemoryRunner for session: {session_id}")
        runner = InMemoryRunner(agent=orchestrator_agent, app_name="agropilot")
        # Create a session in the runner's internal session service before first use
        await runner.session_service.create_session(
            app_name="agropilot",
            user_id="farmer",
            session_id=session_id
        )
        adk_runners[session_id] = runner
        
    return adk_runners[session_id]

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    start_time = time.time()
    session_id = request.session_id
    message = request.message

    logger.info(f"Received message on /chat. Session ID: {session_id}, Length: {len(message)}")

    # 1. Apply Security Guardrails
    is_valid, validation_result = validate_input(message, session_id)
    if not is_valid:
        # If input fails validation, return the explanation response immediately
        response_time_ms = int((time.time() - start_time) * 1000)
        return ChatResponse(
            response=validation_result,
            session_id=session_id,
            tools_used=[],
            response_time_ms=response_time_ms
        )

    # 2. Update Session Memory
    session_store.add_message(session_id, "user", message)
    
    # 3. Retrieve Stored Facts context
    context_prompt = session_store.get_context_prompt(session_id)
    
    # Build augmented user message with session context
    augmented_message = message
    if context_prompt:
        augmented_message = f"{context_prompt}\n\nFarmer's Question: {message}"
        logger.info(f"Injected session context into prompt for session: {session_id}")

    tools_used = []
    response_text = ""

    try:
        # Import ADK elements
        from google.genai import types
        
        # 4. Get or create the ADK runner
        runner = await get_adk_runner(session_id)
        
        # 5. Run the ADK Orchestrator agent
        new_message = types.Content(
            role="user",
            parts=[types.Part.from_text(text=augmented_message)]
        )
        
        logger.info(f"Invoking Orchestrator Agent run for session: {session_id}")
        
        # Process event stream from the runner
        async for event in runner.run_async(
            user_id="farmer",
            session_id=session_id,
            new_message=new_message
        ):
            # Check for final response
            if hasattr(event, "is_final_response") and event.is_final_response():
                if event.content and event.content.parts:
                    response_text = event.content.parts[0].text
                    
            # Capture tool calls made during execution
            if hasattr(event, "content") and event.content and event.content.parts:
                for part in event.content.parts:
                    if hasattr(part, "function_call") and part.function_call:
                        tool_name = part.function_call.name
                        if tool_name not in tools_used:
                            tools_used.append(tool_name)
                            
        # Fallback if response text wasn't captured in stream
        if not response_text:
            logger.warning("Empty response from agent stream. Initiating fallback.")
            response_text = "I am processing your query. Could you please rephrase or try again?"
            
    except Exception as e:
        logger.error(f"Error executing agent workflow for session {session_id}: {e}", exc_info=True)
        response_text = "I experienced a temporary difficulty. Let me search for an answer for you."
        
        # Simple fallback calling search directly to remain operational
        try:
            from tools.search_tool import search_farming_info
            response_text = search_farming_info(message)
            tools_used.append("search_farming_info_fallback")
        except Exception as fallback_err:
            logger.error(f"Fallback search also failed: {fallback_err}")
            response_text = "I'm sorry, I'm currently having trouble connecting to my brain. Please check your API keys and try again."

    # 6. Save Assistant Response to Memory
    session_store.add_message(session_id, "assistant", response_text)
    
    response_time_ms = int((time.time() - start_time) * 1000)
    logger.info(f"Completed chat response in {response_time_ms}ms. Tools used: {tools_used}")
    
    return ChatResponse(
        response=response_text,
        session_id=session_id,
        tools_used=tools_used,
        response_time_ms=response_time_ms
    )

@app.get("/weather/{city}")
def get_weather_endpoint(city: str):
    logger.info(f"Weather lookup request received for city: {city}")
    weather_data = get_weather(city)
    return weather_data

@app.get("/health")
def health_endpoint():
    return {"status": "ok", "version": "1.0.0"}

@app.delete("/session/{session_id}")
def clear_session_endpoint(session_id: str):
    logger.info(f"Request to clear session: {session_id}")
    session_store.clear(session_id)
    reset_rate_limit(session_id)
    if session_id in adk_runners:
        del adk_runners[session_id]
    return {"cleared": True}

# Serve static files (mount this at the end so it doesn't override endpoints)
app.mount("/", StaticFiles(directory="static", html=True), name="static")
