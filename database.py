import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


if __name__ == "__main__":
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM diabetes_data;")
        count = cursor.fetchone()[0]

        print("PostgreSQL baglantisi basarili!")
        print(f"Toplam kayit sayisi: {count}")

        cursor.close()
        conn.close()

    except Exception as e:
        print("Baglanti hatasi:", e)