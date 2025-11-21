import os
import pandas as pd
import requests
import json
import time

# --------------------------
# 1) Setup model access
# --------------------------
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY") or "sk-86fd6fad0d6c46ab9603ddc21f227409"
BASE_URL = os.environ.get("OPENAI_BASE_URL") or "https://tokenfactory.esprit.tn/api"
MODEL_NAME = "hosted_vllm/Llama-3.1-70B-Instruct"

headers = {
    "Authorization": f"Bearer {OPENAI_API_KEY}",
    "Content-Type": "application/json"
}

# --------------------------
# 2) Input and output paths
# --------------------------
input_file = r"C:\Users\Mayez-Pc\Downloads\dataa\unique_home_teams.jsonl"
output_file = r"C:\Users\Mayez-Pc\Downloads\dataa\home_team_to_stadium.jsonl"

# --------------------------
# 3) Load unique home teams
# --------------------------
df_teams = pd.read_json(input_file, lines=True)

# --------------------------
# 4) Query model for each team
# --------------------------
team_stadium_list = []

for i, row in df_teams.iterrows():
    home_team = row["home_team"]
    
    prompt = f"Quel est le stade où l'équipe {home_team} joue ses matchs à domicile ? Réponds uniquement par le nom du stade."
    
    data = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 50
    }
    
    try:
        response = requests.post(f"{BASE_URL}/v1/chat/completions", headers=headers, data=json.dumps(data))
        response.raise_for_status()
        result = response.json()
        stadium = result["choices"][0]["message"]["content"].strip()
        print(f"{home_team} -> {stadium}")
    except Exception as e:
        print(f"Error getting stadium for {home_team}: {e}")
        stadium = "Unknown Stadium"
    
    team_stadium_list.append({"home_team": home_team, "stadium": stadium})
    
    time.sleep(1)  # optional delay to avoid overloading the model

# --------------------------
# 5) Save mapping to JSONL
# --------------------------
with open(output_file, "w", encoding="utf-8") as f:
    for item in team_stadium_list:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print("Done! Stadium mapping saved to:", output_file)
