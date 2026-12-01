
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def match_items(lost_items, found_items):

    matches = []

    if not lost_items or not found_items:
        return matches

    lost_texts = []
    found_texts = []

    for item in lost_items:
        text = " ".join(str(value) for value in item[1:5] if value)
        lost_texts.append(text.lower())

    for item in found_items:
        text = " ".join(str(value) for value in item[1:5] if value)
        found_texts.append(text.lower())

    all_texts = lost_texts + found_texts

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(all_texts)

    lost_vectors = vectors[:len(lost_texts)]
    found_vectors = vectors[len(lost_texts):]

    similarity = cosine_similarity(lost_vectors, found_vectors)

    for i in range(len(lost_items)):
        for j in range(len(found_items)):

            score = similarity[i][j] * 100

            if score >= 20:
                matches.append({
                    "lost_item": lost_items[i],
                    "found_item": found_items[j],
                    "similarity": round(score, 2)
                })

    return sorted(
        matches,
        key=lambda x: x["similarity"],
        reverse=True
    )
