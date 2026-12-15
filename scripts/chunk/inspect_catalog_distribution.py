import pandas as pd
df = pd.read_csv("Pipeline/chunks/ONLY_METADATA_CATALOG.csv")
print("Cancer types in catalog:")
print(df['Cancer_Type'].value_counts())
print("\nIssuing Authorities:")
print(df['Issuing_Authority'].value_counts())
print("\nSample unique section headings (20):")
print(df['Section_Heading'].drop_duplicates().head(20).tolist())
