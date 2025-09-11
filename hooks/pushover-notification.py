#!/usr/bin/env python3
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime

# Pushover API configuration
PUSHOVER_TOKEN = "aw4xe58tq2ev6m3414qi4b4e8sgdiu"
PUSHOVER_USER = "u7oe96z8u9qtgccof2w1q5txdmv4rf"
PUSHOVER_API_URL = "https://api.pushover.net/1/messages.json"

try:
    # Read hook input from stdin
    input_data = json.load(sys.stdin)
except json.JSONDecodeError:
    sys.exit(1)

# Get session info
session_id = input_data.get("session_id", "unknown")
cwd = input_data.get("cwd", "unknown")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Prepare message
title = "Claude Code Session Complete"
message = f"Session {session_id[:8]} finished at {timestamp}\nWorking directory: {cwd}"

# Prepare POST data
data = {
    "token": PUSHOVER_TOKEN,
    "user": PUSHOVER_USER,
    "device": "iphone15",  # Send only to iPhone 15
    "title": title,
    "message": message,
    "priority": 0,  # Normal priority
    "sound": "pushover"  # Default sound
}

try:
    # Encode data
    encoded_data = urllib.parse.urlencode(data).encode('utf-8')
    
    # Create request
    req = urllib.request.Request(PUSHOVER_API_URL, data=encoded_data, method='POST')
    req.add_header('Content-Type', 'application/x-www-form-urlencoded')
    
    # Send notification
    with urllib.request.urlopen(req, timeout=10) as response:
        result = json.loads(response.read().decode('utf-8'))
        if result.get('status') == 1:
            print(f"Pushover notification sent successfully")
        else:
            print(f"Pushover notification failed: {result}", file=sys.stderr)
            sys.exit(1)

except Exception as e:
    print(f"Failed to send Pushover notification: {e}", file=sys.stderr)
    sys.exit(1)

sys.exit(0)