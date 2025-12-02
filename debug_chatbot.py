import asyncio
import os
import sys
import traceback

# Add the current directory to python path
sys.path.append(os.getcwd())

from backend.services.chatbot_service import chat_manager

async def test_chatbot():
    print("Testing Chatbot Logic...")
    
    test_message = "I need to return my order #1002"
    user_email = "test@example.com"
    
    print(f"\nInput Message: {test_message}")
    print(f"User Email: {user_email}")
    
    try:
        print("\nCalling chat_manager.process_message...")
        response = await chat_manager.process_message(test_message, user_email)
        print(f"\nResponse received: {response}")
        
        if "apologize" in response.lower():
            print("\n[WARNING] The chatbot returned an error message (handled gracefully).")
        else:
            print("\n[SUCCESS] Chatbot processed the message successfully!")
            
    except Exception as e:
        print(f"\n[ERROR] Exception occurred:")
        traceback.print_exc()

if __name__ == "__main__":
    # Check if Ollama is reachable
    try:
        import requests
        print("Checking Ollama connection...")
        resp = requests.get("http://localhost:11434")
        print(f"Ollama Status: {resp.status_code} (OK)" if resp.status_code == 200 else f"Ollama Status: {resp.status_code}")
    except Exception as e:
        print(f"Warning: Could not connect to Ollama at localhost:11434. Is it running? Error: {e}")

    asyncio.run(test_chatbot())
