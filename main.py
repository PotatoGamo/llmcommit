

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

def main():
    
    headers = CaseInsensitiveDict()
    headers["x-goog-api-key"] = API_KEY
    headers["Content-Type"] = "application/json"

    data = json.dumps(
        {
            "model": MODEL_ID,
            "input": sys.stdin.read(),
            "system_instruction": "Generate a concise git commit message from the input. Return ::nodiff:: if the input is empty or invalid. If input starts with ::debug::, treat the remainder as a diff description; if no description provided, imagine one. use format `changetype: brief explanation`",
            "cache_control":"off",
            "store":False,
            "generation_config": {
                "thinking_level": "minimal",
                "max_output_tokens": 150
            }
        }
    )


    req = requests.post(ENDPOINT_URL, headers=headers, data=data,timeout=5)

    print(req.status_code)


if __name__ == "__main__":
    main()
