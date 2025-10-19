from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Optional, Dict, Any
import os
from dotenv import load_dotenv
from giftgenie_agent import GiftGenieAgent, GiftRequest, GiftSuggestion
import json
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="GiftGenie AI Agent",
    description="An AI-powered gift recommendation service",
    version="1.0.0"
)

# Initialize the GiftGenie agent
try:
    giftgenie_agent = GiftGenieAgent()
    logger.info("GiftGenie agent initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize GiftGenie agent: {e}")
    giftgenie_agent = None

# Request/Response models
class ChatMessage(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str
    success: bool

class GiftRecommendationRequest(BaseModel):
    recipient_age: Optional[int] = None
    occasion: Optional[str] = None
    price_range: Optional[str] = None
    gender: Optional[str] = None
    interests: Optional[str] = None

class GiftRecommendationResponse(BaseModel):
    suggestions: list
    greeting: str
    success: bool

# Root endpoint
@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """Serve the main chat interface"""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>GiftGenie AI Agent</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
            }
            .container {
                background: white;
                border-radius: 15px;
                padding: 30px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            }
            h1 {
                text-align: center;
                color: #333;
                margin-bottom: 30px;
            }
            .chat-container {
                border: 2px solid #e0e0e0;
                border-radius: 10px;
                height: 400px;
                overflow-y: auto;
                padding: 20px;
                margin-bottom: 20px;
                background: #f9f9f9;
            }
            .message {
                margin-bottom: 15px;
                padding: 10px;
                border-radius: 8px;
                max-width: 80%;
            }
            .user-message {
                background: #007bff;
                color: white;
                margin-left: auto;
                text-align: right;
            }
            .bot-message {
                background: #e9ecef;
                color: #333;
            }
            .input-container {
                display: flex;
                gap: 10px;
            }
            input[type="text"] {
                flex: 1;
                padding: 12px;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 16px;
            }
            button {
                padding: 12px 24px;
                background: #007bff;
                color: white;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                font-size: 16px;
            }
            button:hover {
                background: #0056b3;
            }
            .loading {
                display: none;
                text-align: center;
                color: #666;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎁 GiftGenie AI Agent</h1>
            <div class="chat-container" id="chatContainer">
                <div class="message bot-message">
                    🎁 Welcome to GiftGenie! I'm here to help you find the perfect gift. 
                    Tell me about the recipient and the occasion, and I'll suggest some amazing gift ideas!
                </div>
            </div>
            <div class="loading" id="loading">Thinking...</div>
            <div class="input-container">
                <input type="text" id="messageInput" placeholder="Type your message here..." onkeypress="handleKeyPress(event)">
                <button onclick="sendMessage()">Send</button>
            </div>
        </div>

        <script>
            let sessionId = 'session_' + Math.random().toString(36).substr(2, 9);

            function handleKeyPress(event) {
                if (event.key === 'Enter') {
                    sendMessage();
                }
            }

            async function sendMessage() {
                const input = document.getElementById('messageInput');
                const message = input.value.trim();
                
                if (!message) return;

                // Add user message to chat
                addMessage(message, 'user');
                input.value = '';
                
                // Show loading
                document.getElementById('loading').style.display = 'block';

                try {
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({
                            message: message,
                            session_id: sessionId
                        })
                    });

                    const data = await response.json();
                    
                    if (data.success) {
                        addMessage(data.response, 'bot');
                    } else {
                        addMessage('Sorry, I encountered an error. Please try again.', 'bot');
                    }
                } catch (error) {
                    addMessage('Sorry, I encountered an error. Please try again.', 'bot');
                } finally {
                    document.getElementById('loading').style.display = 'none';
                }
            }

            function addMessage(text, sender) {
                const chatContainer = document.getElementById('chatContainer');
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${sender}-message`;
                messageDiv.textContent = text;
                chatContainer.appendChild(messageDiv);
                chatContainer.scrollTop = chatContainer.scrollHeight;
            }
        </script>
    </body>
    </html>
    """

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "agent_initialized": giftgenie_agent is not None}

# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatMessage):
    """Handle chat messages with the GiftGenie agent"""
    if not giftgenie_agent:
        raise HTTPException(status_code=500, detail="GiftGenie agent not initialized")
    
    try:
        response = giftgenie_agent.process_message(request.message)
        return ChatResponse(
            response=response,
            session_id=request.session_id or "default",
            success=True
        )
    except Exception as e:
        logger.error(f"Error processing chat message: {e}")
        raise HTTPException(status_code=500, detail="Error processing message")

# Gift recommendation endpoint
@app.post("/recommend", response_model=GiftRecommendationResponse)
async def recommend_gifts(request: GiftRecommendationRequest):
    """Get gift recommendations based on criteria"""
    if not giftgenie_agent:
        raise HTTPException(status_code=500, detail="GiftGenie agent not initialized")
    
    try:
        # Build query from request
        query_parts = []
        if request.recipient_age:
            query_parts.append(f"Recipient age: {request.recipient_age}")
        if request.occasion:
            query_parts.append(f"Occasion: {request.occasion}")
        if request.price_range:
            query_parts.append(f"Price range: {request.price_range}")
        if request.gender:
            query_parts.append(f"Gender: {request.gender}")
        if request.interests:
            query_parts.append(f"Interests: {request.interests}")
        
        query = "Find gift suggestions for: " + ", ".join(query_parts)
        
        # Get greeting based on occasion
        greeting = giftgenie_agent.get_greeting(request.occasion)
        
        # Get gift suggestions
        suggestions_response = giftgenie_agent._find_gifts_tool(query)
        
        # Try to parse JSON response
        try:
            suggestions = json.loads(suggestions_response)
        except json.JSONDecodeError:
            # If not JSON, create a simple suggestion
            suggestions = [{"title": "AI Generated Gift", "description": suggestions_response, "price": "Varies", "category": "General"}]
        
        return GiftRecommendationResponse(
            suggestions=suggestions,
            greeting=greeting,
            success=True
        )
        
    except Exception as e:
        logger.error(f"Error generating gift recommendations: {e}")
        raise HTTPException(status_code=500, detail="Error generating recommendations")

# API documentation endpoint
@app.get("/docs")
async def api_docs():
    """Redirect to API documentation"""
    return {"message": "Visit /docs for interactive API documentation"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
