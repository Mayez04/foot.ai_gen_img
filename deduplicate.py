import pandas as pd

input_file = r"C:\Users\Mayez-Pc\Downloads\dataa\football_events_with_matchinfo.jsonl"
output_file = r"C:\Users\Mayez-Pc\Downloads\dataa\dataset_unique.jsonl"

# Load dataset
df = pd.read_json(input_file, lines=True)

# Ensure match_id stays string
df["match_id"] = df["match_id"].astype(str)

# Keep only first occurrence of each match_id
df_unique = df.drop_duplicates(subset="match_id", keep="first")

# Save preserving original formatting
df_unique.to_json(
    output_file,
    orient="records",
    lines=True,
    force_ascii=False,
    date_format="iso"
)

print("Done! Unique dataset saved to:", output_file)
