#!/usr/bin/env python3
"""
Example usage script for GiftGenie AI Agent
This script demonstrates how to use the GiftGenie agent programmatically
"""

import os
import asyncio
from dotenv import load_dotenv
from giftgenie_agent import GiftGenieAgent

# Load environment variables
load_dotenv()

def test_giftgenie_agent():
    """Test the GiftGenie agent with example conversations"""
    
    print("🎁 GiftGenie AI Agent - Example Usage")
    print("=" * 50)
    
    try:
        # Initialize the agent
        print("Initializing GiftGenie agent...")
        agent = GiftGenieAgent()
        print("✅ Agent initialized successfully!")
        
        # Test 1: Basic greeting
        print("\n📝 Test 1: Basic Greeting")
        print("-" * 30)
        response = agent.process_message("Hello! I need help finding a gift.")
        print(f"Agent: {response}")
        
        # Test 2: Gift request with details
        print("\n📝 Test 2: Gift Request with Details")
        print("-" * 30)
        response = agent.process_message(
            "I need a gift for my 25-year-old sister's birthday. "
            "She loves art and books. My budget is around $50."
        )
        print(f"Agent: {response}")
        
        # Test 3: Occasion-specific greeting
        print("\n📝 Test 3: Occasion-Specific Greeting")
        print("-" * 30)
        greetings = [
            ("christmas", "Christmas gift"),
            ("wedding", "Wedding gift"),
            ("graduation", "Graduation gift"),
            ("anniversary", "Anniversary gift")
        ]
        
        for occasion, description in greetings:
            greeting = agent.get_greeting(occasion)
            print(f"{description}: {greeting}")
        
        # Test 4: Gift suggestions tool
        print("\n📝 Test 4: Direct Gift Suggestions")
        print("-" * 30)
        query = """
        Find gift suggestions for:
        - Recipient age: 30
        - Occasion: Birthday
        - Price range: $40-80
        - Gender: Male
        - Interests: Technology, Gaming
        """
        
        suggestions = agent._find_gifts_tool(query)
        print(f"Gift Suggestions: {suggestions}")
        
        print("\n✅ All tests completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure you have:")
        print("1. Set GOOGLE_API_KEY in your .env file")
        print("2. Installed all required dependencies")
        print("3. Valid internet connection")

def interactive_chat():
    """Interactive chat session with the agent"""
    
    print("\n🎁 Interactive Chat Session")
    print("=" * 50)
    print("Type 'quit' to exit, 'help' for commands")
    
    try:
        agent = GiftGenieAgent()
        
        while True:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Agent: Thanks for using GiftGenie! Have a great day! 🎁")
                break
            
            if user_input.lower() == 'help':
                print("Agent: I can help you find the perfect gift! Just tell me:")
                print("- The recipient's age")
                print("- The occasion")
                print("- Your budget")
                print("- Any interests or preferences")
                continue
            
            if not user_input:
                continue
            
            response = agent.process_message(user_input)
            print(f"Agent: {response}")
            
    except KeyboardInterrupt:
        print("\n\nAgent: Chat session ended. Goodbye! 👋")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("Choose an option:")
    print("1. Run automated tests")
    print("2. Start interactive chat")
    print("3. Both")
    
    choice = input("Enter your choice (1/2/3): ").strip()
    
    if choice == "1":
        test_giftgenie_agent()
    elif choice == "2":
        interactive_chat()
    elif choice == "3":
        test_giftgenie_agent()
        interactive_chat()
    else:
        print("Invalid choice. Running tests by default.")
        test_giftgenie_agent()
