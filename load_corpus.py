import pandas as pd
from pathlib import Path

# Load the dataset
data_path = Path(__file__).parent / "data" / "drug_reviews.csv"
ds = pd.read_csv(data_path)


# Identify the text columns
text_columns = [ "benefitsReview", "sideEffectsReview", "commentsReview" ]


# Replace missing text values with empty strings
ds[text_columns] = ds[text_columns].fillna("")


# Concatenate the text columns
ds["text"] = ds["benefitsReview"] + ' ' + ds["sideEffectsReview"] + ' ' + ds["commentsReview"]

# Text cleaning 

# 1. Remove leading and trailing whitespace
ds["text"] = ds["text"].str.strip()

# 2. Remove empty documents
mask = ds["text"] != ""
ds = ds[mask]

# 3. Reset the index 
ds = ds.reset_index(drop=True)


# Create the list of documents
documents = ds["text"].tolist()


# Compute corpus statistics 
num_documents = len(documents)

# Total number of tokens 
num_tokens = sum(len(doc.split()) for doc in documents)


avg_length = num_tokens / num_documents


print(f"Loaded {num_documents} documents")
print(f"{num_documents} documents, {num_tokens} tokens, {round(avg_length)} tokens/doc on average")












