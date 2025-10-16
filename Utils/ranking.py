import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('paraphrase-MiniLM-L6-v2')

def encode_text(text):
    return model.encode(text if text else "")

def compute_similarity(vec1, vec2):
    return cosine_similarity([vec1], [vec2])[0][0]

def combine_requirements(cv_data):
    return ' '.join([
        cv_data.get('skills', ''),
        cv_data.get('education', ''),
        cv_data.get('accomplishments', '')
    ])

def compute_work_similarity(job_tasks_vec, experiences):
    if not experiences:
        return 0.0
    similarities = []
    durations = []
    for exp, dur in experiences:
        exp_vec = encode_text(exp if exp else "")
        sim = compute_similarity(job_tasks_vec, exp_vec)
        similarities.append(sim)
        try:
            durations.append(float(dur) if dur else 0.0)
        except (ValueError, TypeError):
            durations.append(0.0)
    total_duration = sum(durations)
    if total_duration == 0:
        return 0.0
    return sum(sim * dur for sim, dur in zip(similarities, durations)) / total_duration

def compute_overall_similarity(cv_data, job_overview_vec, job_tasks_vec, job_requirements_vec):

    sim_overview = compute_similarity(job_overview_vec, encode_text(cv_data.get('objective', '')))
    sim_work = compute_work_similarity(job_tasks_vec, cv_data.get('experiences', []))
    sim_requirements = compute_similarity(job_requirements_vec, encode_text(combine_requirements(cv_data)))
    
    return np.mean([sim_overview, sim_work, sim_requirements])