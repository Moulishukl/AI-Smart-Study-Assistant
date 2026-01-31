import random

def generate_plan(subjects, hours):
    subjects = [s.strip().title() for s in subjects if s.strip()]
    weights = [random.randint(1, 3) for _ in subjects]
    total_weight = sum(weights)

    plan = {}
    for subject, weight in zip(subjects, weights):
        plan[subject] = round((weight / total_weight) * hours, 2)

    return plan


def weak_topics(subjects):
    subjects = [s.strip().title() for s in subjects if s.strip()]
    return random.sample(subjects, k=max(1, len(subjects)//2))
