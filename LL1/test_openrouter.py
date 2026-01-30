#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script to verify OpenRouter configuration with CrewAI
"""

import os
import sys
from dotenv import load_dotenv
from crewai import LLM

# Fix Windows console encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Load environment variables (override=True to override system env vars)
load_dotenv(override=True)

print("Testing OpenRouter Configuration")
print("=" * 50)

# Check environment variables (OPENROUTER_TEST_MODEL overrides OPENAI_MODEL for manual test)
api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")
model = os.getenv("OPENROUTER_TEST_MODEL") or os.getenv("OPENAI_MODEL")
if os.getenv("OPENROUTER_TEST_MODEL"):
    print("(Using OPENROUTER_TEST_MODEL for this run)")

print(f"API Key: {api_key[:20] + '...' if api_key else 'NOT SET'}")
print(f"Base URL: {base_url}")
print(f"Model: {model}")
print()

if not api_key:
    print("[ERROR] OPENAI_API_KEY not set in .env file")
    exit(1)

if not base_url:
    print("[ERROR] OPENAI_BASE_URL not set in .env file")
    exit(1)

if not model:
    print("[ERROR] OPENAI_MODEL not set in .env file")
    exit(1)

# When using OpenRouter (base_url has openrouter), LiteLLM needs provider prefix
if base_url and "openrouter" in base_url.lower() and not model.startswith("openrouter/"):
    model = f"openrouter/{model}"
    print(f"(Using model ID with provider: {model})")
    print()

# Test LLM initialization
print("\nTesting LLM initialization...")
try:
    # Explicitly pass api_key to ensure it's used
    llm = LLM(
        model=model,
        base_url=base_url,
        api_key=api_key,  # Explicitly pass the API key
        temperature=0.0,
    )
    print("[OK] LLM initialized successfully")
except Exception as e:
    print(f"[ERROR] LLM initialization failed: {e}")
    exit(1)

# Test a simple API call
print("\nTesting API call...")
try:
    messages = [{
        "role": "user",
        "content": "Say 'Hello, OpenRouter works!' if you can read this."
    }]
    # Limit output tokens to stay within OpenRouter credit limits
    response = llm.call(messages=messages)
    print("[OK] API call successful!")
    print(f"Response: {response}")
    
except Exception as e:
    print(f"[ERROR] API call failed: {e}")
    print(f"Error type: {type(e).__name__}")
    
    # Provide specific troubleshooting based on error
    error_str = str(e).lower()
    if "401" in error_str or "unauthorized" in error_str or "authentication" in error_str:
        print("\n[TROUBLESHOOTING]")
        print("   - Check if your OpenRouter API key is valid")
        print("   - Verify the key starts with 'sk-or-v1-'")
        print("   - Make sure you have credits in your OpenRouter account")
    elif "404" in error_str or "not found" in error_str:
        print("\n[TROUBLESHOOTING]")
        print("   - Check if the model name is correct")
        print("   - Verify the model is available on OpenRouter")
        print("   - Try a different model like 'openai/gpt-3.5-turbo'")
    elif "rate limit" in error_str:
        print("\n[TROUBLESHOOTING]")
        print("   - You've hit OpenRouter's rate limit")
        print("   - Wait a moment and try again")
    elif "connection" in error_str or "timeout" in error_str:
        print("\n[TROUBLESHOOTING]")
        print("   - Check your internet connection")
        print("   - Verify OpenRouter is accessible")
    elif "402" in error_str or "credits" in error_str:
        print("\n[TROUBLESHOOTING]")
        print("   - Add credits: https://openrouter.ai/settings/credits")
        print("   - Or set OPENAI_MODEL=openai/gpt-3.5-turbo in .env (uses fewer credits)")
    else:
        print("\n[TROUBLESHOOTING]")
        print("   - Check OpenRouter status: https://openrouter.ai/status")
        print("   - Verify your API key has proper permissions")
        print("   - Try using a different model")
    
    exit(1)

print("\n[SUCCESS] All tests passed! OpenRouter is configured correctly.")