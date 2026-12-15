import pandas as pd
df = pd.read_csv("Pipeline/chunks/ONLY_METADATA_CATALOG.csv")
print("Unique Chunk_Type values:")
print(df['Chunk_Type'].value_counts())
print("\nUnique Section_Heading values (top 20):")
print(df['Section_Heading'].value_counts().head(20))
