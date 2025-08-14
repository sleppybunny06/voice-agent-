#!/usr/bin/env python3
"""
Test script for Voice Agent functionality
"""

import sys
import os
from dotenv import dotenv_values

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test all critical imports"""
    print("🧪 Testing imports...")
    
    try:
        from Backend.TextToSpeech import TextToSpeech
        print("✅ TextToSpeech imported successfully")
    except Exception as e:
        print(f"❌ TextToSpeech error: {e}")
        return False
    
    try:
        from Chatbot import ChatBot
        print("✅ Chatbot imported successfully")
    except Exception as e:
        print(f"❌ Chatbot error: {e}")
        return False
    
    try:
        from Automation import Automation
        print("✅ Automation imported successfully")
    except Exception as e:
        print(f"❌ Automation error: {e}")
        return False
    
    return True

def test_environment():
    """Test environment configuration"""
    print("\n🔧 Testing environment...")
    
    env_vars = dotenv_values(".env")
    required_vars = ["Username", "Assistantname", "GroqAPIKey", "HuggingFaceAPIKey"]
    
    missing_vars = []
    for var in required_vars:
        if not env_vars.get(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"⚠️ Missing environment variables: {', '.join(missing_vars)}")
        print("💡 Please update your .env file with the correct values")
        return False
    else:
        print("✅ Environment variables configured")
        return True

def test_tts():
    """Test text-to-speech functionality"""
    print("\n🔊 Testing Text-to-Speech...")
    
    try:
        from Backend.TextToSpeech import TextToSpeech
        print("🎵 Playing test TTS message...")
        TextToSpeech("Voice agent test successful!")
        print("✅ TTS test completed")
        return True
    except Exception as e:
        print(f"❌ TTS test failed: {e}")
        return False

def test_chatbot():
    """Test chatbot functionality"""
    print("\n🤖 Testing Chatbot...")
    
    try:
        from Chatbot import ChatBot
        response = ChatBot("Hello, this is a test message.")
        print(f"🤖 Chatbot response: {response[:100]}...")
        print("✅ Chatbot test completed")
        return True
    except Exception as e:
        print(f"❌ Chatbot test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Voice Agent Test Suite")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Environment", test_environment),
        ("Text-to-Speech", test_tts),
        ("Chatbot", test_chatbot)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} test failed")
        except Exception as e:
            print(f"❌ {test_name} test error: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Voice Agent is ready to use!")
        print("\n🚀 To start the voice agent, run: python main.py")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    main()