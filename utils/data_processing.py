import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def preprocess_data(input_path="data/heart.csv", output_path="data/cleaned_data.csv"):
    df = pd.read_csv(input_path)

    print('Total Missing Values --> ' , df.isnull().sum().sum())

    # Handle missing values
    df = df.fillna(df.median(numeric_only=True))

    # Normalize numeric columns
    
    numeric_cols = ["age", "trestbps", "chol", "thalach", "oldpeak"]
    scaler = MinMaxScaler()
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    df = preprocess_data()
    print("Data preprocessing completed successfully")
    print("Saved cleaned dataset to: data/cleaned_data.csv")