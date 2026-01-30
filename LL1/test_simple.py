#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple test without emojis to verify OpenRouter works with LL1
"""

import sys
import os
from dotenv import load_dotenv

# Fix Windows console encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Load environment variables
load_dotenv(override=True)

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from flow_only import FlowOnlyDemo

print("=" * 60)
print("Testing OpenRouter with LL1 Flow Demo")
print("=" * 60)
print()

try:
    # Create demo instance
    demo = FlowOnlyDemo(
        topic="API Security Best Practices",
        audience="Enterprise Developers"
    )
    
    print("Starting Flow demo...")
    print()
    
    # Run the demo
    result = demo.kickoff()
    
    print()
    print("=" * 60)
    print("SUCCESS! OpenRouter is working with LL1!")
    print("=" * 60)
    print()
    print("Summary:")
    if isinstance(result, dict):
        print(f"  Approach: {result.get('approach', 'N/A')}")
        print(f"  Total Time: {result.get('total_time', 0):.2f}s")
        print(f"  Stages: {len(result.get('stages', {}))}")
    else:
        print(f"  Result: {str(result)[:100]}...")
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
