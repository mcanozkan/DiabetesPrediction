import pandas as pd
import numpy as np
from database import get_connection


def load_data():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM diabetes_data ORDER BY id;")

    columns = [desc[0] for desc in cursor.description]
    df = pd.DataFrame(cursor.fetchall(), columns=columns)

    cursor.close()
    conn.close()

    return df


def preprocess_data(df):
    df = df.copy()

    df = df.drop(columns=["id"])
    df = df.astype(float)

    zero_columns = [
        "glucose",
        "blood_pressure",
        "skin_thickness",
        "insulin",
        "bmi"
    ]

    df[zero_columns] = df[zero_columns].replace(0, np.nan)

    return df


if __name__ == "__main__":
    df = load_data()
    df = preprocess_data(df)

    print("--- VERI ON ISLEME SONUCLARI ---")
    print(df.head())

    print("\n--- EKSIK DEGERLER ---")
    print(df.isnull().sum())

    print("\n--- VERI SETI BOYUTU ---")
    print(df.shape)