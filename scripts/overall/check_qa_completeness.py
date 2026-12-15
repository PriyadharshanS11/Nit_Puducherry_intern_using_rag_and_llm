import pandas as pd
df = pd.read_csv("Pipeline/chunks/ONLY_METADATA_CATALOG.csv")
null_qa = df['Questions_Answered'].isna().sum()
empty_qa = (df['Questions_Answered'].astype(str).str.strip() == '').sum()
print(f"Null Questions_Answered: {null_qa}")
print(f"Empty Questions_Answered: {empty_qa}")
print(f"Total rows: {len(df)}")
