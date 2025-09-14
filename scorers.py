from sentence_transformers import SentenceTransformer, util

# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")

def cosine_similarity(a, b):
    emb1 = model.encode(a, convert_to_tensor=True)
    emb2 = model.encode(b, convert_to_tensor=True)
    return float(util.pytorch_cos_sim(emb1, emb2))

def instruction_following(prompt, response):
    """
    Measures how well the response aligns with the given prompt.
    Higher similarity = better instruction following.
    """
    return cosine_similarity(prompt, response)

def hallucination_score(response, ground_truth):
    """
    Measures how close the response is to the ground truth.
    Lower similarity = more hallucination.
    """
    return cosine_similarity(response, ground_truth)

def assumption_control(response, ground_truth):
    """
    Penalizes responses that are unnecessarily long
    (adding extra assumptions not in ground truth).
    """
    length_ratio = len(response.split()) / max(1, len(ground_truth.split()))
    return 1.0 if length_ratio <= 1.5 else max(0, 1.5 / length_ratio)

def coherence_accuracy(response, ground_truth):
    """
    Another semantic similarity check (like correctness & coherence).
    """
    return cosine_similarity(response, ground_truth)
