# Practical 12: Compare k-NN, Decision Tree and Naive Bayes on a toy dataset.
# Dataset: classify a fruit using weight (grams) and surface (0=smooth, 1=rough).

DATA = [
    ((150, 0), "Apple"), ((170, 0), "Apple"), ((140, 0), "Apple"),
    ((130, 1), "Orange"), ((160, 1), "Orange"), ((155, 1), "Orange"),
    ((180, 0), "Apple"), ((120, 1), "Orange")
]

def knn_predict(train, sample, k=3):
    distances = []
    for features, label in train:
        distance = sum((a-b)**2 for a, b in zip(features, sample)) ** 0.5
        distances.append((distance, label))
    distances.sort()
    votes = {}
    for _, label in distances[:k]:
        votes[label] = votes.get(label, 0) + 1
    return max(votes, key=votes.get)

def simple_decision_tree(sample):
    weight, surface = sample
    # A small hand-built decision tree learned for this illustrative toy data.
    if surface == 1:
        return "Orange"
    return "Apple" if weight >= 145 else "Orange"

def train_naive_bayes(data):
    labels = sorted({label for _, label in data})
    model = {}
    for label in labels:
        rows = [features for features, y in data if y == label]
        means = [sum(row[i] for row in rows) / len(rows) for i in range(2)]
        variances = []
        for i in range(2):
            variance = sum((row[i] - means[i])**2 for row in rows) / len(rows)
            variances.append(max(variance, 1e-6))
        model[label] = (len(rows) / len(data), means, variances)
    return model

def gaussian_probability(x, mean, variance):
    import math
    return (1 / math.sqrt(2 * math.pi * variance)) * math.exp(
        -((x - mean)**2) / (2 * variance))

def naive_bayes_predict(model, sample):
    scores = {}
    for label, (prior, means, variances) in model.items():
        score = prior
        for i in range(2):
            score *= gaussian_probability(sample[i], means[i], variances[i])
        scores[label] = score
    return max(scores, key=scores.get)

if __name__ == "__main__":
    test_samples = [(165, 0), (135, 1), (175, 1)]
    nb_model = train_naive_bayes(DATA)
    print("Toy fruit dataset: weight, surface (0=smooth, 1=rough)")
    print("Algorithms compared: k-NN, simple decision tree, Gaussian Naive Bayes")
    for sample in test_samples:
        print("\\nInput:", sample)
        print("k-NN prediction:", knn_predict(DATA, sample))
        print("Decision Tree prediction:", simple_decision_tree(sample))
        print("Naive Bayes prediction:", naive_bayes_predict(nb_model, sample))
