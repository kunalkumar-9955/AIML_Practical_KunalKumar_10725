"""
Practical 28: Demonstrate bias-variance tradeoff with varying model complexity.
Uses polynomial regression on a synthetic dataset and compares train/test MSE.
Install: pip install numpy scikit-learn
Run: python Practical_28_Bias_Variance_Tradeoff.py
"""

import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split


def main():
    rng = np.random.default_rng(7)
    X = np.linspace(-3, 3, 100).reshape(-1, 1)
    y = np.sin(X[:, 0]) + rng.normal(0, 0.25, size=100)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=7
    )

    print("Degree | Train MSE | Test MSE")
    print("------------------------------")
    for degree in [1, 2, 3, 5, 10, 15]:
        model = make_pipeline(PolynomialFeatures(degree), LinearRegression())
        model.fit(X_train, y_train)
        train_error = mean_squared_error(y_train, model.predict(X_train))
        test_error = mean_squared_error(y_test, model.predict(X_test))
        print(f"{degree:>6} | {train_error:>9.4f} | {test_error:>8.4f}")


if __name__ == "__main__":
    main()
