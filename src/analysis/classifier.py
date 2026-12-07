from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

class NewsClassifier:
    def __init__(self):
        self.models = {
            "naive_bayes": MultinomialNB(),
            "logistic_regression": LogisticRegression(random_state=42, max_iter=1000),
            "svm": SVC(random_state=42, probability=True, kernel="linear")
        }
        self.model = self.models["logistic_regression"]

    def train_and_evaluate(self, X, y, test_size=0.2) -> dict:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42, stratify=y)
        results = {}
        for name, clf in self.models.items():
            clf.fit(X_train, y_train)
            results[name] = {"accuracy": round(float(accuracy_score(y_test, clf.predict(X_test))), 4)}
        return results
