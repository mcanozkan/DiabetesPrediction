import pandas as pd
from database import get_connection

conn = get_connection()

cursor = conn.cursor()
cursor.execute("SELECT * FROM diabetes_data ORDER BY id;")

columns = [desc[0] for desc in cursor.description]
df = pd.DataFrame(cursor.fetchall(), columns=columns)

cursor.close()
conn.close()

print("\n--- ILK 5 KAYIT ---")
print(df.head())

print("\n--- VERI SETI BOYUTU ---")
print(df.shape)

print("\n--- EKSIK DEGERLER ---")
print(df.isnull().sum())

print("\n--- SIFIR DEGERLER ---")
print((df == 0).sum())

print("\n--- DIYABET DAGILIMI ---")
print(df["outcome"].value_counts())