from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_match(resume_text, jd_text):
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf = vectorizer.fit_transform([resume_text, jd_text])

    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    score = round(score * 100, 2)

    features = vectorizer.get_feature_names_out()
    resume_vec = tfidf[0].toarray()[0]
    jd_vec = tfidf[1].toarray()[0]

    missing = [features[i] for i in range(len(features)) if jd_vec[i] > 0 and resume_vec[i] == 0]

    return score, missing[:10]
