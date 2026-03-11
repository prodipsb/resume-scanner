from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


roles = [
    "backend developer",
    "frontend developer",
    "full stack developer",
    "data scientist"
]

training_text = [
    "python api node backend database",
    "react javascript css html frontend ui",
    "react node api database full stack",
    "machine learning python pandas ai"
]

vectorizer = TfidfVectorizer()
# Fit and transform the training text
X_train = vectorizer.fit_transform(training_text)


model  = LogisticRegression()
model.fit(X_train, roles)

def predict_role(resume_text):
    X_test = vectorizer.transform([resume_text])
    predicted_role = model.predict(X_test)
    return predicted_role[0]

