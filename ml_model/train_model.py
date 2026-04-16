import pandas as pd
import joblib
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report


def train_model(path="data/cleaned_data.csv"):
    df = pd.read_csv(path)

    X = df.drop("target", axis=1)
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = DecisionTreeClassifier(random_state=42)
    params = {
        "max_depth": [3, 5, 7, 10],
        "min_samples_split": [2, 5, 10]
    }

    grid = GridSearchCV(model, params, cv=5, scoring="accuracy")
    grid.fit(X_train, y_train)

    best_model = grid.best_estimator_
    preds = best_model.predict(X_test)

    print(classification_report(y_test, preds))

    joblib.dump(best_model, "ml_model/heart_model.pkl")
    return best_model


if __name__ == "__main__":
    print("Training Decision Tree model...")
    model = train_model()
    print("Training completed successfully")
    print("Model saved to: ml_model/heart_model.pkl")