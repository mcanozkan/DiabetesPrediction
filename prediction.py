import joblib
import pandas as pd
import numpy as np
import psycopg2
import os

from pathlib import Path
from dotenv import load_dotenv

# Veritabani bilgilerini yukle
load_dotenv(Path(__file__).parent / ".env")

# Egitilmis modeli yukle
model = joblib.load(
    Path(__file__).parent / "random_forest.pkl"
)


def make_prediction(data):

    columns = [
        "pregnancies",
        "glucose",
        "blood_pressure",
        "skin_thickness",
        "insulin",
        "bmi",
        "diabetes_pedigree_function",
        "age"
    ]

    df = pd.DataFrame([data], columns=columns)

    zero_columns = [
        "glucose",
        "blood_pressure",
        "skin_thickness",
        "insulin",
        "bmi"
    ]

    df[zero_columns] = df[zero_columns].replace(
        0, np.nan
    )

    prediction = int(model.predict(df)[0])
    probability = float(model.predict_proba(df)[0][1])

    return prediction, probability


def save_prediction(data, prediction, probability):

    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    try:
        with conn:
            with conn.cursor() as cursor:

                query = """
                    INSERT INTO predictions (
                        pregnancies,
                        glucose,
                        blood_pressure,
                        skin_thickness,
                        insulin,
                        bmi,
                        diabetes_pedigree_function,
                        age,
                        prediction,
                        probability,
                        model_name
                    )
                    VALUES (
                        %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s
                    )
                    RETURNING prediction_id;
                """

                values = (
                    data["pregnancies"],
                    data["glucose"],
                    data["blood_pressure"],
                    data["skin_thickness"],
                    data["insulin"],
                    data["bmi"],
                    data["diabetes_pedigree_function"],
                    data["age"],
                    prediction,
                    probability,
                    "Random Forest"
                )

                cursor.execute(query, values)
                prediction_id = cursor.fetchone()[0]

        return prediction_id

    finally:
        conn.close()

def get_prediction_history():

    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    try:
        with conn.cursor() as cursor:

            cursor.execute("""
                SELECT * FROM predictions
                ORDER BY prediction_id DESC;
            """)

            rows = cursor.fetchall()

            columns = [
                desc[0] for desc in cursor.description
            ]

            return pd.DataFrame(rows, columns=columns)

    finally:
        conn.close()
if __name__ == "__main__":

    sample_data = {
        "pregnancies": 2,
        "glucose": 150,
        "blood_pressure": 80,
        "skin_thickness": 30,
        "insulin": 120,
        "bmi": 32.5,
        "diabetes_pedigree_function": 0.5,
        "age": 45
    }

    prediction, probability = make_prediction(sample_data)

    print("--- DIYABET TAHMIN SONUCU ---")
    print("Model: Random Forest")
    print("Tahmin:", prediction)
    print(f"Pozitif sinif olasiligi: %{probability * 100:.2f}")

    if prediction == 1:
        print("Sonuc: Diyabet pozitif tahmini")
    else:
        print("Sonuc: Diyabet negatif tahmini")

    prediction_id = save_prediction(
        sample_data,
        prediction,
        probability
    )

    print("Tahmin veritabanina basariyla kaydedildi!")
    print("Tahmin ID:", prediction_id)