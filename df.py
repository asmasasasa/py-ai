"""
Day 5 Activity: JSON + File Handling mini workflow.
Tasks:
1) Load training config from JSON
2) Simulate training results (dict)
3) Save results to JSON safely
"""

import json
from pathlib import Path
 
def load_trin(path: str):
    with open(path, "r") as f:
        return json.load(f)
a=load_trin("test.json")
print(a)

# TODO: Load config.json from disk
# TODO: Print config values
# TODO: Create results dict and write to results.json

# Hint: use Path and with open(...)
