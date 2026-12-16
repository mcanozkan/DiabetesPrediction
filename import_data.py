import os
import psycopg2
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)
try:
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM public.diabetes_data;")

    if cursor.fetchone()[0] == 0:
        csv_path = Path(__file__).parent / "diabetes.csv"

        with open(csv_path, "r", encoding="utf-8-sig") as file:
            cursor.copy_expert("""
                COPY public.diabetes_data (
                    pregnancies,
                    glucose,
                    blood_pressure,
                    skin_thickness,
                    insulin,
                    bmi,
                    diabetes_pedigree_function,
                    age,
                    outcome
                )
                FROM STDIN
                WITH (FORMAT CSV, HEADER TRUE)
            """, file)

        conn.commit()
        print("Veri aktarimi basarili!")
    else:
        print("Tablo zaten veri iceriyor. Aktarim yapilmadi.")

    cursor.execute("SELECT COUNT(*) FROM public.diabetes_data;")
    print("Toplam kayit sayisi:", cursor.fetchone()[0])

except Exception as e:
    conn.rollback()
    print("Hata:", e)

finally:
    conn.close()