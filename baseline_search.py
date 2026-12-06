from load_corpus import documents, ds
import sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

if len(sys.argv) < 2:
    print("Error: please provide a search query.")
    sys.exit(1)

query = sys.argv[1]

    
# Vectorizer creation
vectorizer = TfidfVectorizer()

# Vectorization of all documents

# fit(): learns the corpus vocabulary and computes IDF weights.
# transform(): converts documents into numerical TF-IDF vectors.
# fit_transform(): combines both operations.
X = vectorizer.fit_transform(documents) 


# Extraction of vocabulary
vocabulary = vectorizer.get_feature_names_out()

# vectorization of request
query_vector = vectorizer.transform([query])

# Calculate cosine similarity scores
similarities = cosine_similarity(query_vector, X)

similarities = similarities.flatten()

# Sort of documents
sorted_indices = similarities.argsort()[::-1]

# Select the five most relevant documents
top_indices = sorted_indices[:5]

# Display the search query
print(f'\nQuery: "{query}"\n')

# Recover the content and metadata of the documents

for rank, i in enumerate(top_indices, start=1):
    document = documents[i]
    score = similarities[i]
    drug_name = ds.iloc[i]["urlDrugName"]

    print(f"{rank}. (score {score:.3f}) {drug_name}")
    print(f"{document[:200]}{'...' if len(document) > 200 else ''}\n")














