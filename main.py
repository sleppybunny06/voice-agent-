#!/usr/bin/env python3
"""
Voice Agent Main Application
This is the main entry point for the voice agent system.
"""

import asyncio
import sys
import os
from dotenv import dotenv_values

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Backend.TextToSpeech import TextToSpeech
from Chatbot import ChatBot
from Automation import Automation
from recognize import AuthenticateFace

def check_environment():
    """Check if all required environment variables are set"""
    env_vars = dotenv_values(".env")
    required_vars = ["Username", "Assistantname", "GroqAPIKey", "HuggingFaceAPIKey"]
    
    missing_vars = []
    for var in required_vars:
        if not env_vars.get(var) or env_vars.get(var) == f"your_{var.lower()}_here":
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing or incomplete environment variables: {', '.join(missing_vars)}")
        print("Please update your .env file with the correct API keys and information.")
        return False
    
    print("✅ Environment variables are properly configured.")
    return True

def main():
    """Main function to run the voice agent"""
    print("🤖 Voice Agent Starting...")
    
    # Check environment setup
    if not check_environment():
        return
    
    # Load environment variables
    env_vars = dotenv_values(".env")
    username = env_vars.get("Username", "User")
    assistant_name = env_vars.get("Assistantname", "JARVIS")
    
    print(f"👋 Hello {username}! {assistant_name} is initializing...")
    
    # Initialize TTS
    TextToSpeech(f"Hello {username}! {assistant_name} is starting up.")
    
    try:
        # Check if face recognition model exists
        import os
        if os.path.exists("Backend/facelock/trainer/trainer.yml"):
            print("🔐 Starting face authentication...")
            auth_result = AuthenticateFace()
            
            if auth_result == 1:
                print("✅ Authentication successful!")
                TextToSpeech("Authentication successful. Welcome back!")
            else:
                print("❌ Authentication failed!")
                TextToSpeech("Authentication failed. Access denied.")
                return
        else:
            print("⚠️ Face recognition model not found. Skipping authentication.")
            print("💡 To set up face recognition, run: python samples.py then python trainer.py")
            TextToSpeech("Face recognition not set up. Continuing with voice agent.")
            
    except Exception as e:
        print(f"⚠️ Face authentication error: {e}")
        print("Continuing without face authentication...")
        TextToSpeech("Face authentication unavailable. Continuing with voice agent.")
    
    # Main interaction loop
    print("🎤 Voice Agent is ready! Type 'quit' to exit.")
    TextToSpeech("Voice agent is ready. How can I help you today?")
    
    while True:
        try:
            user_input = input("\n💬 You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                TextToSpeech("Goodbye! Have a great day!")
                print("👋 Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Check if it's an automation command
            automation_commands = ['open ', 'close ', 'play ', 'content ', 'google search ', 'youtube search ', 'system ']
            
            if any(user_input.lower().startswith(cmd) for cmd in automation_commands):
                print("🔧 Processing automation command...")
                asyncio.run(Automation([user_input.lower()]))
            else:
                # Use chatbot for general conversation
                print("💭 Thinking...")
                response = ChatBot(user_input)
                print(f"🤖 {assistant_name}: {response}")
                TextToSpeech(response)
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            TextToSpeech("Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            TextToSpeech("Sorry, I encountered an error. Please try again.")

if __name__ == "__main__":
    main()