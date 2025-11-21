import pandas as pd

# --------------------------
# 1) Paths
# --------------------------
# Full match dataset
match_file = r"C:\Users\Mayez-Pc\Downloads\dataa\dataset_unique.jsonl"

# Stadium mapping
stadium_file = r"C:\Users\Mayez-Pc\Downloads\dataa\home_team_to_stadium.jsonl"

# Output file
output_file = r"C:\Users\Mayez-Pc\Downloads\dataa\dataset_affiches_final.jsonl"

# --------------------------
# 2) Load datasets
# --------------------------
df_matches = pd.read_json(match_file, lines=True)
df_stadiums = pd.read_json(stadium_file, lines=True)

# --------------------------
# 3) Create a dictionary mapping home_team -> stadium
# --------------------------
stadium_dict = dict(zip(df_stadiums["home_team"], df_stadiums["stadium"]))

# --------------------------
# 4) Map stadiums to matches
# --------------------------
df_matches["stadium"] = df_matches["home_team"].map(stadium_dict)

# --------------------------
# 5) Generate description
# --------------------------
df_matches["description"] = (
    "High-quality football match poster, modern sports graphic design " + df_matches["competition"] +
    " match " + df_matches["season"] + ": " +
    df_matches["home_team"] + " vs " +
    df_matches["away_team"] + " on " +
    df_matches["date"].astype(str) +
    " at " + df_matches["stadium"] +", with :Dynamic lighting, bold typography, clean layout, team colors theme, "
        "professional football poster style, ultra-detailed"
)

# --------------------------
# 6) Keep only match_id and description
# --------------------------
df_affiches = df_matches[["match_id", "description"]]

# --------------------------
# 7) Save final JSONL
# --------------------------
df_affiches.to_json(output_file, orient="records", lines=True, force_ascii=False)

print("Done! Final poster descriptions saved to:", output_file)
