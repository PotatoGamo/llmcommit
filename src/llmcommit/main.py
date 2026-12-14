

import sys
import json
import os
import requests
from requests.structures import CaseInsensitiveDict
from dotenv import load_dotenv

load_dotenv()
MODEL_ID = "gemini-3.1-flash-lite"
API_KEY = os.getenv("GEMINIAPI")
ENDPOINT_URL = "https://generativelanguage.googleapis.com/v1/interactions"

def fallback_commit_message(diff):
    return "fallback commit message"

def main():
    diff = sys.stdin.read()
    
    headers = CaseInsensitiveDict()
    headers["x-goog-api-key"] = API_KEY
    headers["Content-Type"] = "application/json"

    data = json.dumps(
        {
            "model": MODEL_ID,
            "input": diff,
            "system_instruction": "Generate a concise git commit message from the input. Return ::nodiff:: if the input is empty or invalid. If input starts with ::debug::, treat the remainder as a diff description; if no description provided, imagine one. use format `changetype: brief explanation`",
            "cache_control":"off",
            "store":False,
            "generation_config": {
                "thinking_level": "minimal",
                "max_output_tokens": 150
            }
        }
    )


    resp = requests.post(ENDPOINT_URL, headers=headers, data=data,timeout=15)
    '''
    {
        "steps": [
            {
            "content": [
                {
                "text": "Hello! I'm functioning perfectly and ready to assist you.\n\nHow are you doing today?"
                }
            ]
            }
        ]
    }
    '''
    respjson = resp.json()
    # print(json.dumps(respjson, indent=4))
    commit_message = next((d for d in respjson["steps"] if "content" in d), None)
    commit_message = commit_message["content"][0]['text'] if commit_message is not None else fallback_commit_message(diff)
    print(commit_message)


if __name__ == "__main__":
    main()
