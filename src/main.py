import pandas as pd
import os
from rules_engine import RuleEngine

engine = RuleEngine("rules.yaml")

input_path = "data/source_a/encounters.csv"

df = pd.read_csv(input_path)

clean_df, quarantine_df = engine.apply_rules(df)

os.makedirs("output", exist_ok=True)

clean_df.to_csv("output/clean.csv", index=False)
quarantine_df.to_csv("output/quarantine.csv", index=False)

print("Processing completed!")
print(f"Clean records: {len(clean_df)}")
print(f"Quarantine records: {len(quarantine_df)}")
