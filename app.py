import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from html import escape

from prediction import (
    make_prediction,
    save_prediction,
    get_prediction_history
)

BASE_DIR = Path(__file__).parent


# SAYFA AYARLARI

st.set_page_config(
    page_title="Diabetes Prediction System",
    layout="wide",
    initial_sidebar_state="expanded"
)


# CSS DOSYASINI YUKLE

def load_css():

    css_paths = [
        BASE_DIR / "style.css",
        BASE_DIR / "assets" / "style.css",
        BASE_DIR / "styles" / "style.css",
        BASE_DIR / ".streamlit" / "style.css"
    ]

    for css_path in css_paths:

        if css_path.exists():

            st.html(
                f"<style>{css_path.read_text(encoding='utf-8')}</style>"
            )

            return


load_css()


# EK GORSEL TASARIM AYARLARI

st.html("""
<style>

.stApp {
    background-color: #F2F7FA;
    color: #12344A;
    font-family: 'Inter', Arial, sans-serif;
}

h1, h2, h3 {
    color: #12344A;
    font-family: 'Inter', Arial, sans-serif;
    font-weight: 700;
}

[data-testid="stSidebar"] {
    background-color: #12344A;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 10px;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE7ED;
    border-top: 4px solid #0D9488;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 4px 12px rgba(18, 52, 74, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #64748B;
}

[data-testid="stMetricValue"] {
    color: #12344A;
    font-weight: 700;
}

[data-testid="stForm"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE7ED;
    border-radius: 14px;
    padding: 24px;
}

.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    border-radius: 8px;
    font-weight: 600;
    min-height: 42px;
}

.stButton button[kind="primary"],
.stFormSubmitButton button[kind="primary"] {
    background-color: #0D9488;
    color: #FFFFFF;
    border: none;
}

.stButton button[kind="primary"]:hover,
.stFormSubmitButton button[kind="primary"]:hover {
    background-color: #0F766E;
    color: #FFFFFF;
}

[data-testid="stDataFrame"] {
    border: 1px solid #DCE7ED;
    border-radius: 10px;
    overflow: hidden;
}

.hero-container {
    background: linear-gradient(
        120deg,
        #12344A,
        #155E75
    );
    border-radius: 16px;
    padding: 40px;
    margin-bottom: 28px;
    color: white;
}

.hero-label {
    color: #99F6E4;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 14px;
}

.hero-title {
    font-size: 36px;
    font-weight: 700;
    line-height: 1.3;
    margin-bottom: 15px;
    color: #FFFFFF;
}

.hero-description {
    font-size: 16px;
    line-height: 1.7;
    color: #DCEAF1;
}

.feature-card {
    background-color: #FFFFFF;
    border: 1px solid #DCE7ED;
    border-left: 4px solid #0D9488;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 16px;
    min-height: 145px;
    box-shadow: 0 4px 12px rgba(18, 52, 74, 0.04);
}

.feature-title {
    color: #12344A;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 10px;
}

.feature-description {
    color: #64748B;
    font-size: 14px;
    line-height: 1.6;
}

.section-label {
    color: #0F766E;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}

.footer-text {
    color: #64748B;
    font-size: 12px;
    text-align: center;
    padding: 20px;
}

</style>
""")


# YARDIMCI TASARIM FONKSIYONLARI

def page_heading(category, title, description):

    st.html(
        f'<div class="section-label">{escape(category)}</div>'
    )

    st.title(title)

    st.caption(description)

    st.divider()


def feature_card(title, description):

    st.html(f"""
<div class="feature-card">
    <div class="feature-title">{escape(title)}</div>
    <div class="feature-description">{escape(description)}</div>
</div>
""")


def show_footer():

    st.divider()

    st.html("""
<div class="footer-text">
    Diabetes Prediction System | Version 1.0
    <br>
    Educational &amp; Research Application
</div>
""")


# SIDEBAR - YAN MENU

st.sidebar.title("Diabetes Prediction")

st.sidebar.caption("Health Data Analytics")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigasyon",
    [
        "Ana Sayfa",
        "Diyabet Tahmini",
        "Tahmin Geçmişi",
        "İstatistikler",
        "Model Performansı",
        "Proje Hakkında"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Python | Machine Learning | PostgreSQL"
)

st.sidebar.caption("Version 1.0")

st.sidebar.caption(
    "Eğitim ve araştırma amaçlı uygulama"
)


# ANA SAYFA

if page == "Ana Sayfa":

    st.html("""
<div class="hero-container">

    <div class="hero-label">
        HEALTH TECHNOLOGY &amp; DATA SCIENCE
    </div>

    <div class="hero-title">
        Diabetes Prediction System
    </div>

    <div class="hero-description">
        Biyolojik ve klinik verileri makine öğrenmesi
        algoritmalarıyla analiz eden, PostgreSQL destekli
        diyabet tahmin ve veri analizi platformu.
    </div>

</div>
""")

    st.caption(
        "Bu uygulama eğitim amaçlıdır ve tıbbi tanı aracı değildir."
    )

    st.header("Proje Özeti")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Veri Seti Boyutu", 768)

    try:

        metrics = pd.read_csv(
            BASE_DIR / "model_metrics.csv"
        )

        col2.metric(
            "Eğitilen Model",
            len(metrics)
        )

        rf_metrics = metrics[
            metrics["Model"] == "Random Forest"
        ]

        if not rf_metrics.empty:

            rf_accuracy = (
                rf_metrics["Accuracy"].iloc[0] * 100
            )

            col3.metric(
                "Random Forest Accuracy",
                f"%{rf_accuracy:.2f}"
            )

        else:

            col3.metric(
                "Random Forest Accuracy",
                "-"
            )

    except Exception:

        col2.metric("Eğitilen Model", "-")

        col3.metric("Random Forest Accuracy", "-")

    try:

        history = get_prediction_history()

        col4.metric(
            "Kayıtlı Tahmin",
            len(history)
        )

    except Exception:

        col4.metric("Kayıtlı Tahmin", "-")

    st.divider()

    st.header("Sistem Özellikleri")

    feature1, feature2, feature3 = st.columns(3)

    with feature1:

        feature_card(
            "Makine Öğrenmesi",
            "Random Forest algoritması ile biyolojik "
            "ve klinik verilerden diyabet sınıfı tahmini."
        )

        feature_card(
            "Tahmin İstatistikleri",
            "Kayıtlı tahminlerin istatistiksel analizi "
            "ve grafiklerle görselleştirilmesi."
        )

    with feature2:

        feature_card(
            "Veritabanı Yönetimi",
            "Tahmin sonuçlarının PostgreSQL veritabanında "
            "saklanması ve yönetilmesi."
        )

        feature_card(
            "Model Performansı",
            "Accuracy, Precision, Recall ve F1 Score "
            "metrikleriyle model karşılaştırması."
        )

    with feature3:

        feature_card(
            "Tahmin Geçmişi",
            "Önceki tahminlerin görüntülenmesi ve "
            "pozitif veya negatif olarak filtrelenmesi."
        )

        feature_card(
            "Veri Raporlama",
            "Filtrelenen tahmin kayıtlarının CSV "
            "formatında dışa aktarılması."
        )

    st.info(
        "Başlamak için sol menüden bir bölüm seçiniz."
    )


# DIYABET TAHMIN SAYFASI

elif page == "Diyabet Tahmini":

    page_heading(
        "PREDICTION MODULE",
        "Diyabet Tahmini",
        "Tahmin oluşturmak için aşağıdaki bilgileri giriniz."
    )

    st.header("Hasta Bilgileri")

    st.caption(
        "Eğitim amaçlı örnek veriler kullanınız. "
        "Sıfır girilen bazı ölçümler model tarafından "
        "eksik veri olarak değerlendirilir."
    )

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            pregnancies = st.number_input(
                "Gebelik Sayısı",
                min_value=0,
                max_value=20,
                value=2
            )

            glucose = st.number_input(
                "Glukoz (mg/dL)",
                min_value=0,
                max_value=300,
                value=150
            )

            blood_pressure = st.number_input(
                "Diyastolik Kan Basıncı (mmHg)",
                min_value=0,
                max_value=200,
                value=80
            )

            skin_thickness = st.number_input(
                "Deri Kalınlığı (mm)",
                min_value=0,
                max_value=100,
                value=30
            )

        with col2:

            insulin = st.number_input(
                "İnsülin (µU/mL)",
                min_value=0,
                max_value=900,
                value=120
            )

            bmi = st.number_input(
                "Vücut Kitle İndeksi (BMI)",
                min_value=0.0,
                max_value=80.0,
                value=32.5,
                step=0.1
            )

            diabetes_pedigree_function = st.number_input(
                "Diyabet Aile Geçmişi Skoru",
                min_value=0.0,
                max_value=3.0,
                value=0.500,
                step=0.001,
                format="%.3f"
            )

            age = st.number_input(
                "Yaş",
                min_value=21,
                max_value=100,
                value=35
            )

        submitted = st.form_submit_button(
            "Diyabet Tahmini Yap",
            type="primary",
            width="stretch"
        )

    if submitted:

        patient_data = {
            "pregnancies": pregnancies,
            "glucose": glucose,
            "blood_pressure": blood_pressure,
            "skin_thickness": skin_thickness,
            "insulin": insulin,
            "bmi": bmi,
            "diabetes_pedigree_function":
                diabetes_pedigree_function,
            "age": age
        }

        try:

            prediction, probability = make_prediction(
                patient_data
            )

            st.divider()

            st.header("Tahmin Sonucu")

            result1, result2 = st.columns(2)

            with result1:

                st.metric(
                    "Tahmin Sınıfı",
                    "Pozitif" if prediction == 1
                    else "Negatif"
                )

            with result2:

                st.metric(
                    "Pozitif Sınıf Olasılığı",
                    f"%{probability * 100:.2f}"
                )

            st.progress(float(probability))

            if prediction == 1:

                st.warning(
                    "Model pozitif sınıf tahmini oluşturdu."
                )

            else:

                st.success(
                    "Model negatif sınıf tahmini oluşturdu."
                )

            st.info(
                "Kullanılan model: Random Forest"
            )

            st.caption(
                "Bu sonuç tıbbi tanı niteliği taşımaz. "
                "Hesaplanan olasılık klinik olarak "
                "doğrulanmış kişisel hastalık riski değildir."
            )

            try:

                prediction_id = save_prediction(
                    patient_data,
                    prediction,
                    probability
                )

                st.success(
                    "Tahmin veritabanına başarıyla kaydedildi!"
                )

                st.write(
                    f"Tahmin ID: {prediction_id}"
                )

            except Exception as e:

                st.error(
                    f"Veritabanı kayıt hatası: {e}"
                )

        except Exception as e:

            st.error(
                f"Tahmin oluşturulamadı: {e}"
            )


# TAHMIN GECMISI SAYFASI

elif page == "Tahmin Geçmişi":

    page_heading(
        "DATABASE MANAGEMENT",
        "Tahmin Geçmişi",
        "Veritabanına kaydedilen tahminleri görüntüleyiniz."
    )

    try:

        history = get_prediction_history()

        if history.empty:

            st.info(
                "Henüz kayıtlı tahmin bulunmuyor."
            )

        else:

            selected_filter = st.radio(
                "Tahmin sonucuna göre filtrele",
                ["Tümü", "Pozitif", "Negatif"],
                horizontal=True
            )

            if selected_filter == "Pozitif":

                filtered_history = history[
                    history["prediction"] == 1
                ].copy()

            elif selected_filter == "Negatif":

                filtered_history = history[
                    history["prediction"] == 0
                ].copy()

            else:

                filtered_history = history.copy()

            count1, count2 = st.columns(2)

            count1.metric(
                "Toplam Kayıt",
                len(history)
            )

            count2.metric(
                "Gösterilen Kayıt",
                len(filtered_history)
            )

            st.divider()

            display_history = filtered_history.copy()

            display_history["prediction"] = (
                display_history["prediction"].map({
                    1: "Pozitif",
                    0: "Negatif"
                })
            )

            display_history["probability"] = (
                display_history["probability"]
                .astype(float)
                .apply(lambda x: f"%{x * 100:.2f}")
            )

            display_history["prediction_date"] = (
                pd.to_datetime(
                    display_history["prediction_date"]
                ).dt.strftime("%d.%m.%Y %H:%M:%S")
            )

            display_history = display_history.rename(
                columns={
                    "prediction_id": "Tahmin ID",
                    "pregnancies": "Gebelik Sayısı",
                    "glucose": "Glukoz (mg/dL)",
                    "blood_pressure": "Kan Basıncı (mmHg)",
                    "skin_thickness": "Deri Kalınlığı (mm)",
                    "insulin": "İnsülin (µU/mL)",
                    "bmi": "Vücut Kitle İndeksi",
                    "diabetes_pedigree_function":
                        "Aile Geçmişi Skoru",
                    "age": "Yaş",
                    "prediction": "Tahmin Sonucu",
                    "probability": "Pozitif Sınıf Olasılığı",
                    "model_name": "Kullanılan Model",
                    "prediction_date": "Tahmin Tarihi"
                }
            )

            if display_history.empty:

                st.info(
                    "Seçilen filtreye uygun kayıt bulunamadı."
                )

            else:

                st.dataframe(
                    display_history,
                    width="stretch",
                    hide_index=True
                )

                csv_data = display_history.to_csv(
                    index=False,
                    sep=";"
                ).encode("utf-8-sig")

                file_names = {
                    "Tümü": "tum_tahminler.csv",
                    "Pozitif": "pozitif_tahminler.csv",
                    "Negatif": "negatif_tahminler.csv"
                }

                st.download_button(
                    label="Tahmin Geçmişini CSV Olarak İndir",
                    data=csv_data,
                    file_name=file_names[selected_filter],
                    mime="text/csv",
                    on_click="ignore"
                )

                st.caption(
                    "CSV dosyası seçili filtreye ait "
                    "kayıtları içerir."
                )

    except Exception as e:

        st.error(
            f"Tahmin geçmişi yüklenemedi: {e}"
        )


# ISTATISTIKLER SAYFASI

elif page == "İstatistikler":

    page_heading(
        "DATA ANALYTICS",
        "Tahmin İstatistikleri",
        "Veritabanındaki tüm tahminlerin istatistiksel özeti."
    )

    try:

        history = get_prediction_history()

        if history.empty:

            st.info(
                "Henüz istatistik oluşturacak kayıt bulunmuyor."
            )

        else:

            total = len(history)

            positive = int(
                (history["prediction"] == 1).sum()
            )

            negative = int(
                (history["prediction"] == 0).sum()
            )

            average_probability = (
                history["probability"]
                .astype(float)
                .mean() * 100
            )

            stat1, stat2, stat3, stat4 = st.columns(4)

            stat1.metric(
                "Toplam Tahmin",
                total
            )

            stat2.metric(
                "Pozitif Tahmin",
                positive
            )

            stat3.metric(
                "Negatif Tahmin",
                negative
            )

            stat4.metric(
                "Ort. Pozitif Sınıf Olasılığı",
                f"%{average_probability:.2f}"
            )

            st.caption(
                "İstatistikler veritabanındaki "
                "tüm tahminleri kapsar."
            )

            st.divider()

            st.header("Tahmin Dağılımı")

            chart1, chart2 = st.columns(2)

            # DONUT GRAFIGI

            with chart1:

                st.subheader("Yüzdesel Dağılım")

                labels = ["Pozitif", "Negatif"]

                values = [positive, negative]

                colors = ["#155E75", "#14B8A6"]

                pie_data = [
                    (label, value, color)
                    for label, value, color
                    in zip(labels, values, colors)
                    if value > 0
                ]

                if pie_data:

                    fig, ax = plt.subplots(
                        figsize=(5, 4)
                    )

                    fig.patch.set_facecolor("#F2F7FA")

                    ax.set_facecolor("#F2F7FA")

                    ax.pie(
                        [item[1] for item in pie_data],
                        labels=[
                            item[0] for item in pie_data
                        ],
                        colors=[
                            item[2] for item in pie_data
                        ],
                        autopct="%1.1f%%",
                        startangle=90,
                        pctdistance=0.78,
                        wedgeprops={
                            "width": 0.38,
                            "edgecolor": "#F2F7FA",
                            "linewidth": 3
                        },
                        textprops={
                            "fontsize": 10,
                            "color": "#12344A"
                        }
                    )

                    ax.text(
                        0,
                        0.05,
                        str(total),
                        ha="center",
                        va="center",
                        fontsize=26,
                        fontweight="bold",
                        color="#12344A"
                    )

                    ax.text(
                        0,
                        -0.17,
                        "Toplam Tahmin",
                        ha="center",
                        va="center",
                        fontsize=10,
                        color="#64748B"
                    )

                    ax.axis("equal")

                    st.pyplot(fig)

                    plt.close(fig)

            # SUTUN GRAFIGI

            with chart2:

                st.subheader("Tahmin Sayıları")

                fig, ax = plt.subplots(
                    figsize=(5, 4)
                )

                fig.patch.set_facecolor("#F2F7FA")

                ax.set_facecolor("#F2F7FA")

                bars = ax.bar(
                    ["Pozitif", "Negatif"],
                    [positive, negative],
                    color=["#155E75", "#14B8A6"],
                    width=0.5
                )

                ax.bar_label(
                    bars,
                    padding=5,
                    color="#12344A",
                    fontsize=11
                )

                ax.set_ylabel(
                    "Tahmin Sayısı",
                    color="#64748B"
                )

                ax.set_ylim(
                    0,
                    max(positive, negative, 1) * 1.25
                )

                ax.grid(
                    axis="y",
                    alpha=0.2
                )

                ax.set_axisbelow(True)

                ax.spines["top"].set_visible(False)

                ax.spines["right"].set_visible(False)

                ax.spines["left"].set_color("#CBD5E1")

                ax.spines["bottom"].set_color("#CBD5E1")

                ax.tick_params(
                    colors="#64748B"
                )

                fig.tight_layout()

                st.pyplot(fig)

                plt.close(fig)

            st.caption(
                "Grafikler kayıtlı model tahminlerini gösterir. "
                "Gerçek hastalık sıklığını temsil etmez."
            )

    except Exception as e:

        st.error(
            f"İstatistikler yüklenemedi: {e}"
        )


# MODEL PERFORMANSI SAYFASI

elif page == "Model Performansı":

    page_heading(
        "MACHINE LEARNING EVALUATION",
        "Model Performans Karşılaştırması",
        "Logistic Regression ve Random Forest modellerinin "
        "test veri seti üzerindeki performansları."
    )

    try:

        metrics = pd.read_csv(
            BASE_DIR / "model_metrics.csv"
        )

        metric_columns = [
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ]

        model_columns = st.columns(len(metrics))

        for index, (_, row) in enumerate(
            metrics.iterrows()
        ):

            model_columns[index].metric(
                f"{row['Model']} Accuracy",
                f"%{row['Accuracy'] * 100:.2f}"
            )

        st.divider()

        st.subheader("Model Performans Tablosu")

        display_metrics = metrics.copy()

        for column in metric_columns:

            display_metrics[column] = (
                display_metrics[column] * 100
            ).map(lambda value: f"%{value:.2f}")

        st.dataframe(
            display_metrics,
            width="stretch",
            hide_index=True
        )

        st.divider()

        st.subheader("Performans Grafiği")

        chart_metrics = metrics.set_index("Model")[
            metric_columns
        ].T * 100

        st.bar_chart(
            chart_metrics,
            stack=False,
            color=["#14B8A6", "#155E75"],
            x_label="Performans Metriği",
            y_label="Performans (%)"
        )

        best_model = metrics.loc[
            metrics["Accuracy"].idxmax()
        ]

        st.success(
            f"En yüksek Accuracy değerine sahip model: "
            f"{best_model['Model']} "
            f"(%{best_model['Accuracy'] * 100:.2f})"
        )

        st.divider()

        st.subheader("Performans Metrikleri")

        metric1, metric2 = st.columns(2)

        with metric1:

            feature_card(
                "Accuracy",
                "Doğru sınıflandırılan örneklerin "
                "tüm örneklere oranıdır."
            )

            feature_card(
                "Recall",
                "Gerçek pozitif örneklerin ne kadarının "
                "doğru tespit edildiğini gösterir."
            )

        with metric2:

            feature_card(
                "Precision",
                "Pozitif olarak tahmin edilen örneklerin "
                "ne kadarının gerçekten pozitif olduğunu gösterir."
            )

            feature_card(
                "F1 Score",
                "Precision ve Recall değerlerinin "
                "harmonik ortalamasıdır."
            )

        st.caption(
            "Performans sonuçları ayrılmış test veri setinden "
            "elde edilmiştir. Klinik geçerlilik göstermez."
        )

    except FileNotFoundError:

        st.warning(
            "Model performans dosyası bulunamadı. "
            "Önce train_model.py dosyasını çalıştırınız."
        )

    except Exception as e:

        st.error(
            f"Model performans sonuçları yüklenemedi: {e}"
        )


# PROJE HAKKINDA SAYFASI

elif page == "Proje Hakkında":

    page_heading(
        "PROJECT INFORMATION",
        "Proje Hakkında",
        "Projenin bilimsel ve teknolojik altyapısı."
    )

    st.header("Projenin Amacı")

    st.write(
        "Bu proje, biyolojik ve klinik verilerden yararlanarak "
        "makine öğrenmesi algoritmaları ile diyabet sınıfı "
        "tahmini oluşturmak amacıyla geliştirilmiştir."
    )

    st.divider()

    st.header("Kullanılan Teknolojiler")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:

        feature_card(
            "Programlama ve Veri Analizi",
            "Python, Pandas ve NumPy"
        )

    with tech2:

        feature_card(
            "Makine Öğrenmesi",
            "Scikit-learn, Joblib ve Matplotlib"
        )

    with tech3:

        feature_card(
            "Arayüz ve Veritabanı",
            "Streamlit, PostgreSQL ve Psycopg2"
        )

    st.divider()

    st.header("Veri Seti")

    st.write(
        "Projede Pima Indians Diabetes Database "
        "veri seti kullanılmıştır."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Toplam Veri", 768)

    col2.metric("Eğitim Verisi", 614)

    col3.metric("Test Verisi", 154)

    st.divider()

    st.header("Makine Öğrenmesi Modelleri")

    model1, model2 = st.columns(2)

    with model1:

        feature_card(
            "Logistic Regression",
            "İkili sınıflandırma problemlerinde kullanılan "
            "istatistiksel makine öğrenmesi algoritması."
        )

    with model2:

        feature_card(
            "Random Forest Classifier",
            "Birden fazla karar ağacının sonuçlarını "
            "birleştiren topluluk öğrenmesi algoritması."
        )

    st.divider()

    st.header("Model Girdileri")

    inputs = pd.DataFrame({
        "Parametre": [
            "Gebelik Sayısı",
            "Glukoz",
            "Diyastolik Kan Basıncı",
            "Deri Kalınlığı",
            "İnsülin",
            "Vücut Kitle İndeksi",
            "Diyabet Aile Geçmişi Skoru",
            "Yaş"
        ],
        "Birim": [
            "Adet",
            "mg/dL",
            "mmHg",
            "mm",
            "µU/mL",
            "kg/m²",
            "Skor",
            "Yıl"
        ]
    })

    st.dataframe(
        inputs,
        width="stretch",
        hide_index=True
    )

    st.divider()

    st.header("Bilimsel Sınırlılıklar")

    st.write(
        "Kullanılan veri seti, 21 yaş ve üzerindeki "
        "Pima kökenli kadınlardan elde edilmiştir. "
        "Bu nedenle model sonuçları tüm popülasyonlara "
        "doğrudan genellenemez."
    )

    st.write(
        "Model tarafından hesaplanan pozitif sınıf olasılığı, "
        "klinik olarak doğrulanmış kişisel hastalık riski değildir."
    )

    st.warning(
        "Bu uygulama yalnızca eğitim ve araştırma amaçlıdır. "
        "Tıbbi tanı veya tedavi amacıyla kullanılmamalıdır."
    )


# ALT BILGI

show_footer()