from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()

def generate_embeddings(texts):
    return vectorizer.fit_transform(texts)
