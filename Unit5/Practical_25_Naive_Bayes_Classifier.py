"""
Practical 25: Naive Bayes classifier on a small dataset.
Uses scikit-learn's GaussianNB and reports a held-out test result.
Install: pip install scikit-learn
Run: python Practical_25_Naive_Bayes_Classifier.py
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report


def main():
    dataset = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        dataset.data, dataset.target, test_size=0.2,
        random_state=42, stratify=dataset.target
    )
    model = GaussianNB()
    model.fit(X_train, y_train)  # Learn class-conditional distributions.
    predictions = model.predict(X_test)
    print(f"Test accuracy: {accuracy_score(y_test, predictions):.2%}")
    print(classification_report(y_test, predictions, target_names=dataset.target_names))


if __name__ == "__main__":
    main()
