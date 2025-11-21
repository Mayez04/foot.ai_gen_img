import json
import os

INPUT_JSONL = "dataset_affiches_final.jsonl"
OUTPUT_DIR = "training_data"

os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(INPUT_JSONL, "r", encoding="utf-8") as f:
    for line in f:
        entry = json.loads(line)

        match_id = entry["match_id"]
        prompt = entry["description"]

        # caption file
        caption_path = os.path.join(OUTPUT_DIR, f"{match_id}.txt")
        with open(caption_path, "w", encoding="utf-8") as c:
            c.write(prompt)

print("Captions generated in:", OUTPUT_DIR)
