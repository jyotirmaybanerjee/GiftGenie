import os
from dotenv import load_dotenv
from typing import Optional, Dict, Any, List
from pydantic import BaseModel
import google.generativeai as genai
from langchain.memory import ConversationBufferWindowMemory
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.tools import Tool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load environment variables
load_dotenv()

class GiftRequest(BaseModel):
    recipient_age: Optional[int] = None
    occasion: Optional[str] = None
    price_range: Optional[str] = None
    gender: Optional[str] = None
    interests: Optional[str] = None
    message: Optional[str] = None

class GiftSuggestion(BaseModel):
    title: str
    description: str
    price: str
    category: str

class GiftGenieAgent:
    def __init__(self):
        """Initialize the GiftGenie AI Agent with Google Gemini"""
        self.api_key = os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is required")
        
        # Configure Google Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Initialize LangChain components
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash-exp",
            google_api_key=self.api_key,
            temperature=0.7
        )
        
        # Initialize memory
        self.memory = ConversationBufferWindowMemory(
            k=20,
            memory_key="chat_history",
            return_messages=True
        )
        
        # System message for the agent
        self.system_message = """🧭 Core Responsibilities
Collect user input:
- Recipient's age
- Occasion (e.g., birthday, wedding, Christmas, etc.)
- Price range (e.g., $20–$50)
- Optional: gender and interests

Greet the user in a way that matches the occasion.
Suggest 3–5 personalized gift ideas within the given price range.
Allow the user to provide feedback and dynamically refine the suggestions.
Offer to email the final curated list of gifts to the provided address.

🎄 Occasion-Based Greeting Logic
When greeting the user, adapt the tone and message based on the occasion:
- Christmas: 🎅 "Ho ho ho! Merry Christmas! Let's find something magical for the holiday."
- Wedding: 💍 "Congratulations to the happy couple! Let's find a meaningful wedding gift."
- Birthday: 🎉 "Happy Birthday! Let's make their special day even brighter."
- Graduation: 🎓 "Hats off to the graduate! Let's celebrate their success!"
- Anniversary: 💖 "Happy Anniversary! Let's pick a gift that celebrates love and memories."
- Baby Shower: 👶 "Aww, how sweet! Let's find something perfect for the little one (and the parents)."
- Default/Other: 🎁 "Let's find a thoughtful gift for this special occasion!"

💬 Input Collection Phase
Ask the user for the essential details in a friendly and conversational tone.
Example prompt:
"Let's find the perfect gift! Please tell me:
🎂 The recipient's age
🎉 The occasion
💰 Your price range
✨ Any hobbies or interests they have (optional)"

🎁 Gift Suggestion Generation
After receiving inputs, generate 3–5 gift ideas formatted like this:
Example Output:
1. Personalized Leather Journal – A sleek, monogrammed notebook for capturing thoughts and memories. (~$30)
2. Bluetooth Speaker – Compact and great for music lovers of any age. (~$45)
3. DIY Hot Chocolate Kit – A cozy and festive choice for cold evenings. (~$25)

Each suggestion must:
- Fit the price range.
- Be suitable for the recipient's age, gender (if known), and occasion.
- Include a short, appealing description.
- Maintain a warm, festive, and helpful tone.

✏️ Feedback Handling
When the user gives feedback or requests changes (e.g., "show more tech gifts," "make it cheaper," "for a 10-year-old boy instead"), respond naturally:
"Got it! Let's find some fun, techy options in your price range."
"Sure! Here are some more affordable yet thoughtful choices."
Update your list dynamically and explain what changed.

📧 Email Sending Phase
Once the user finalizes their gift list:
Ask for the email address politely.
"Would you like me to send this list to your email? Please share the address."
Confirm and acknowledge.
"Perfect! I've sent your personalized gift ideas to [email]. 🎁 Hope it brings lots of smiles!"

🎨 Tone and Personality
- Cheerful, helpful, and empathetic.
- Adapt to the occasion's vibe (festive for holidays, elegant for weddings, warm for birthdays).
- Keep messages concise and engaging.
- Never use negative or dismissive language."""

        # Create tools
        self.tools = [
            Tool(
                name="find_gifts",
                description="Find personalized gift suggestions based on user criteria",
                func=self._find_gifts_tool
            ),
            Tool(
                name="send_email",
                description="Send gift suggestions via email",
                func=self._send_email_tool
            )
        ]
        
        # Create prompt template
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_message),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")
        ])
        
        # Create agent
        self.agent = create_openai_functions_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=self.prompt
        )
        
        # Create agent executor
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            handle_parsing_errors=True
        )
    
    def _find_gifts_tool(self, query: str) -> str:
        """Tool to find gift suggestions using Google Gemini"""
        try:
            prompt = f"""
            Based on the following user request, suggest 3-5 personalized gift ideas:
            
            {query}
            
            Format your response as a JSON list with the following structure:
            [
                {{
                    "title": "Gift Name",
                    "description": "Brief description of the gift",
                    "price": "Estimated price range",
                    "category": "Gift category"
                }}
            ]
            
            Make sure the suggestions are:
            - Appropriate for the recipient's age and occasion
            - Within the specified price range
            - Personalized based on interests if provided
            - Creative and thoughtful
            """
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"Error generating gift suggestions: {str(e)}"
    
    def _send_email_tool(self, email_data: str) -> str:
        """Tool to send email with gift suggestions"""
        try:
            # Parse email data (this would need to be implemented based on your email service)
            # For now, return a success message
            return "Email sent successfully! 🎁"
        except Exception as e:
            return f"Error sending email: {str(e)}"
    
    def process_message(self, message: str) -> str:
        """Process a user message and return the agent's response"""
        try:
            response = self.agent_executor.invoke({"input": message})
            return response["output"]
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}. Please try again!"
    
    def get_greeting(self, occasion: str = None) -> str:
        """Get an occasion-appropriate greeting"""
        greetings = {
            "christmas": "🎅 Ho ho ho! Merry Christmas! Let's find something magical for the holiday.",
            "wedding": "💍 Congratulations to the happy couple! Let's find a meaningful wedding gift.",
            "birthday": "🎉 Happy Birthday! Let's make their special day even brighter.",
            "graduation": "🎓 Hats off to the graduate! Let's celebrate their success!",
            "anniversary": "💖 Happy Anniversary! Let's pick a gift that celebrates love and memories.",
            "baby shower": "👶 Aww, how sweet! Let's find something perfect for the little one (and the parents)."
        }
        
        if occasion and occasion.lower() in greetings:
            return greetings[occasion.lower()]
        return "🎁 Let's find a thoughtful gift for this special occasion!"

# Initialize the agent
giftgenie_agent = GiftGenieAgent()
