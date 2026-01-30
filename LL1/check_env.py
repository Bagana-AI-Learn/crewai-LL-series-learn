#!/usr/bin/env python3
"""
Check .env file for errors
"""

import os
from dotenv import load_dotenv

print("Checking .env file...")
print("=" * 50)

# Load environment variables
try:
    load_dotenv(override=True)
    print("[OK] .env file loaded successfully")
except Exception as e:
    print(f"[ERROR] Failed to load .env: {e}")
    exit(1)

# Check all variables
print("\nEnvironment Variables:")
print("-" * 50)

vars_to_check = [
    "OPENAI_API_KEY",
    "OPENAI_BASE_URL", 
    "OPENAI_MODEL",
    "DEMO_TOPIC",
    "DEMO_AUDIENCE",
    "DEMO_TEMPERATURE"
]

errors = []
for var in vars_to_check:
    value = os.getenv(var)
    if value:
        # Mask API key
        if "API_KEY" in var:
            display_value = value[:20] + "..." if len(value) > 20 else value
        else:
            display_value = value
        print(f"[OK] {var}: {display_value}")
    else:
        print(f"[WARNING] {var}: NOT SET")
        if var in ["OPENAI_API_KEY", "OPENAI_BASE_URL", "OPENAI_MODEL"]:
            errors.append(f"{var} is required but not set")

# Check for common issues
print("\nChecking for common issues:")
print("-" * 50)

# Check if quotes are causing issues
demo_topic = os.getenv("DEMO_TOPIC", "")
demo_audience = os.getenv("DEMO_AUDIENCE", "")

if demo_topic.startswith('"') and demo_topic.endswith('"'):
    print("[INFO] DEMO_TOPIC has quotes - this is OK, python-dotenv handles it")
if demo_audience.startswith('"') and demo_audience.endswith('"'):
    print("[INFO] DEMO_AUDIENCE has quotes - this is OK, python-dotenv handles it")

# Check model format
model = os.getenv("OPENAI_MODEL", "")
if model and "/" not in model and model.startswith("openai/"):
    print("[INFO] Model format looks correct")

if errors:
    print("\n[ERRORS FOUND]")
    for error in errors:
        print(f"  - {error}")
    exit(1)
else:
    print("\n[SUCCESS] No errors found in .env file!")
    print("All required variables are set correctly.")
