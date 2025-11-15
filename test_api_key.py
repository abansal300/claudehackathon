#!/usr/bin/env python3
"""
Debug script to test Anthropic API key configuration.
Run this to verify your API key is set up correctly before running the main app.
"""

import os
from dotenv import load_dotenv
from anthropic import Anthropic

print("🔍 Testing Anthropic API Key Configuration\n")

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("ANTHROPIC_API_KEY")

if not api_key:
    print("❌ ERROR: ANTHROPIC_API_KEY not found in environment variables")
    print("\nPlease:")
    print("1. Create a .env file in this directory")
    print("2. Add: ANTHROPIC_API_KEY=sk-ant-your-key-here")
    print("3. Make sure the file is named exactly '.env' (with the dot)")
    exit(1)

print(f"✓ Found API key (length: {len(api_key)} characters)")

# Strip whitespace (common issue)
api_key = api_key.strip()
print(f"✓ After stripping whitespace (length: {len(api_key)} characters)")

# Check format
if not api_key.startswith('sk-ant-'):
    print(f"❌ ERROR: API key format appears incorrect")
    print(f"   Expected to start with 'sk-ant-', but it starts with '{api_key[:7]}'")
    print(f"   First 20 characters: {api_key[:20]}...")
    print("\nPlease check your API key from https://console.anthropic.com")
    exit(1)

print(f"✓ API key format looks correct (starts with 'sk-ant-')")

# Try to initialize client
try:
    print("\n🔄 Attempting to initialize Anthropic client...")
    client = Anthropic(api_key=api_key)
    print("✓ Client initialized successfully")
except Exception as e:
    print(f"❌ ERROR: Failed to initialize client: {e}")
    exit(1)

# Try a simple API call
try:
    print("\n🔄 Attempting test API call...")
    # Try multiple model names to find one that works
    models_to_try = [
        "claude-3-5-sonnet-20240620",
        "claude-3-5-sonnet",
        "claude-3-sonnet-20240229",
        "claude-3-haiku-20240307",
        "claude-3-opus-20240229"
    ]
    
    working_model = None
    response = None
    
    for model_name in models_to_try:
        try:
            print(f"   Trying model: {model_name}...")
            response = client.messages.create(
                model=model_name,
                max_tokens=50,
                messages=[
                    {
                        "role": "user",
                        "content": "Say 'Hello' if you can read this."
                    }
                ]
            )
            working_model = model_name
            print(f"   ✓ Success with {model_name}!")
            break
        except Exception as model_error:
            error_str = str(model_error)
            if "404" in error_str or "not_found" in error_str.lower():
                continue  # Try next model
            else:
                # Different error, might be auth or rate limit
                raise model_error
    
    if not working_model:
        raise Exception("None of the tested models are available. This might indicate an API access issue or account restrictions.")
    print(f"✅ SUCCESS! API key is working!")
    print(f"   Working model: {working_model}")
    print(f"   Response: {response.content[0].text}")
    print(f"\n🎉 Your API key is valid and ready to use!")
    print(f"\n⚠️  IMPORTANT: Update your app.py to use model: '{working_model}'")
except Exception as e:
    error_msg = str(e)
    print(f"\n❌ ERROR: API call failed")
    print(f"   Error type: {type(e).__name__}")
    print(f"   Error message: {error_msg}")
    
    if "authentication" in error_msg.lower() or "invalid" in error_msg.lower() or "401" in error_msg:
        print("\n💡 Troubleshooting tips:")
        print("   1. Make sure your API key is copied correctly (no extra spaces)")
        print("   2. Check that your API key is active at https://console.anthropic.com")
        print("   3. Verify your API key starts with 'sk-ant-'")
        print("   4. Try regenerating your API key if it's still not working")
    elif "rate_limit" in error_msg.lower() or "429" in error_msg:
        print("\n💡 You've hit a rate limit. Wait a moment and try again.")
    else:
        print("\n💡 Check the Anthropic API documentation:")
        print("   https://docs.anthropic.com/en/api/errors")
    
    exit(1)

