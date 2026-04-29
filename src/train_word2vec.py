from gensim.models import Word2Vec
from preprocess import load_lines, tokenize


DATA_PATH = "data/job_descriptions.txt"
MODEL_PATH = "models/word2vec.model"


def train_model():
    texts = load_lines(DATA_PATH)
    sentences = [tokenize(text) for text in texts]

    model = Word2Vec(
        sentences=sentences,
        vector_size=300,
        window=5,
        min_count=1,
        workers=4,
        sg=1
    )

    model.save(MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")


if __name__ == "__main__":
    train_model()