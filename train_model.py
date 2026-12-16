import joblib
import pandas as pd

from pathlib import Path
from preprocessing import load_data, preprocess_data

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

BASE_DIR = Path(__file__).parent

# Verileri PostgreSQL'den al
df = preprocess_data(load_data())

# Bagimsiz ve bagimli degiskenler
X = df.drop(columns=["outcome"])
y = df["outcome"].astype(int)

# Egitim ve test verilerini ayir
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Modeller
models = {
    "Logistic Regression": Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000))
    ]),

    "Random Forest": Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(
            n_estimators=100,
            random_state=42
        ))
    ])
}

# Model performans sonuclari
metrics_results = []

print("--- VERI DAGILIMI ---")
print("Egitim verisi:", len(X_train))
print("Test verisi:", len(X_test))

# Modelleri egit ve degerlendir
for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(
        y_test, predictions, zero_division=0
    )
    recall = recall_score(
        y_test, predictions, zero_division=0
    )
    f1 = f1_score(
        y_test, predictions, zero_division=0
    )

    print(f"\n--- {name} ---")
    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    # Performans sonuclarini listeye ekle
    metrics_results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    })

    # Egitilmis modeli kaydet
    filename = name.lower().replace(" ", "_") + ".pkl"

    joblib.dump(model, BASE_DIR / filename)

    print("Model kaydedildi:", filename)

# Performans sonuclarini CSV dosyasina kaydet
metrics_df = pd.DataFrame(metrics_results)

metrics_df.to_csv(
    BASE_DIR / "model_metrics.csv",
    index=False
)

print("\n--- MODEL PERFORMANS SONUCLARI ---")
print(metrics_df)

print("\nModel performans sonuclari kaydedildi!")
print("Dosya: model_metrics.csv")