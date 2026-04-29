import numpy as np
from gensim.models import Word2Vec
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import tokenize, load_lines


MODEL_PATH = "models/word2vec.model"
SKILLS_PATH = "data/skills.txt"


def text_vector(text, model):
    tokens = tokenize(text)

    vectors = []
    for token in tokens:
        if token in model.wv:
            vectors.append(model.wv[token])

    if len(vectors) == 0:
        return np.zeros(model.vector_size)

    return np.mean(vectors, axis=0)


def rank_skills(job_description, top_k=10):
    model = Word2Vec.load(MODEL_PATH)
    skills = load_lines(SKILLS_PATH)

    job_vec = text_vector(job_description, model)

    results = []

    for skill in skills:
        skill_vec = text_vector(skill, model)

        score = cosine_similarity(
            job_vec.reshape(1, -1),
            skill_vec.reshape(1, -1)
        )[0][0]

        results.append({
            "skill": skill,
            "score": float(score)
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results[:top_k]


if __name__ == "__main__":
    job_description = """
    We are looking for a deep learning engineer with experience in Python,
    PyTorch, computer vision, neural networks, and model deployment.
    """

    results = rank_skills(job_description, top_k=10)

    for item in results:
        print(f"{item['skill']}: {item['score']:.4f}")