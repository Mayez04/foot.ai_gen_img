import pandas as pd
import json

# --------------------------
# 1) Load your dataset
# --------------------------
input_file = r"C:\Users\Mayez-Pc\Downloads\dataa\dataset_unique.jsonl"
df = pd.read_json(input_file, lines=True)

# --------------------------
# 2) Extract unique home teams
# --------------------------
unique_home_teams = df["home_team"].unique()
df_home_teams = pd.DataFrame(unique_home_teams, columns=["home_team"])

# --------------------------
# 3) Save this to JSONL to query the model once
# --------------------------
home_teams_file = r"C:\Users\Mayez-Pc\Downloads\dataa\unique_home_teams.jsonl"
df_home_teams.to_json(home_teams_file, orient="records", lines=True, force_ascii=False)

print(f"Saved unique home teams to: {home_teams_file}")
