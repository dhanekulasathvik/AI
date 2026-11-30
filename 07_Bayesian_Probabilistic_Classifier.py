# Practical 7: Simple probabilistic classifier using Bayes' theorem.
# Toy example: predict whether a student passes based on study hours.
from collections import Counter, defaultdict

DATA = [
    (1, "No"), (2, "No"), (2, "No"), (3, "No"),
    (4, "Yes"), (5, "Yes"), (6, "Yes"), (7, "Yes"),
    (8, "Yes"), (9, "Yes")
]

def bucket(hours):
    return "Low" if hours <= 3 else "High"

def train_naive_bayes(data):
    class_counts = Counter(label for _, label in data)
    feature_counts = defaultdict(Counter)
    for hours, label in data:
        feature_counts[label][bucket(hours)] += 1
    return class_counts, feature_counts, len(data)

def predict(hours, model):
    class_counts, feature_counts, total = model
    feature = bucket(hours)
    scores = {}
    for label, count in class_counts.items():
        # Laplace smoothing avoids zero probabilities.
        prior = count / total
        likelihood = (feature_counts[label][feature] + 1) / (count + 2)
        scores[label] = prior * likelihood
    predicted = max(scores, key=scores.get)
    return predicted, scores

if __name__ == "__main__":
    model = train_naive_bayes(DATA)
    print("Training examples:", DATA)
    for hours in (2, 6):
        label, scores = predict(hours, model)
        print(f"Study hours={hours}: predicted result={label}")
        print("Class scores:", {k: round(v, 4) for k, v in scores.items()})
