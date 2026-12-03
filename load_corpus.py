import pandas as pd
from pathlib import Path

# Load the dataset
data_path = Path(__file__).parent / "data" / "drug_reviews.csv"
ds = pd.read_csv(data_path)

# Select the textual columns
text_columns = [
    "benefitsReview",
    "sideEffectsReview",
    "commentsReview"
]

# Replace missing textual values with empty strings
ds[text_columns] = ds[text_columns].fillna("")

# Combine the textual columns into a single document
ds["text"] = (
    ds["benefitsReview"] + " " +
    ds["sideEffectsReview"] + " " +
    ds["commentsReview"]
)

# Remove unnecessary whitespace
ds["text"] = ds["text"].str.strip()

# Remove empty documents
ds = ds[ds["text"] != ""].reset_index(drop=True)

# Create the list of documents
documents = ds["text"].tolist()

# Compute corpus statistics
num_documents = len(documents)
num_tokens = sum(len(doc.split()) for doc in documents)
avg_length = num_tokens / num_documents

# Display corpus statistics
print(f"Loaded {num_documents} documents")
print(f"{num_documents} documents, {num_tokens} tokens, "
      f"{avg_length:.0f} tokens/doc on average")
