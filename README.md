
# Diabetes Prediction System

## Proje Hakkında

Diabetes Prediction System, biyolojik ve klinik verileri makine öğrenmesi algoritmalarıyla analiz eden, PostgreSQL destekli bir diyabet tahmin ve veri analizi platformudur.

Bu proje, bilgisayar mühendisliği ile moleküler biyoloji ve genetik disiplinlerini bir araya getirerek sağlık verilerinin analiz edilmesi ve makine öğrenmesi yöntemleriyle değerlendirilmesi amacıyla geliştirilmiştir.

## Projenin Amacı

- Biyolojik ve klinik verileri analiz etmek.
- Makine öğrenmesi ile diyabet sınıfı tahmini gerçekleştirmek.
- Farklı makine öğrenmesi algoritmalarının performanslarını karşılaştırmak.
- Tahmin sonuçlarını PostgreSQL veritabanında saklamak.
- Sağlık verilerini kullanıcı dostu bir arayüz üzerinden görselleştirmek.

## Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Uygulama geliştirme |
| Streamlit | Web arayüzü |
| PostgreSQL | Veritabanı yönetimi |
| Scikit-learn | Makine öğrenmesi |
| Pandas | Veri analizi |
| NumPy | Sayısal işlemler |
| Matplotlib | Veri görselleştirme |
| Psycopg2 | PostgreSQL bağlantısı |
| Joblib | Eğitilmiş modellerin saklanması |
| Python-dotenv | Ortam değişkenlerinin yönetimi |
| HTML ve CSS | Arayüz tasarımı |
| Git ve GitHub | Versiyon kontrolü |

## Veri Seti

Projede Pima Indians Diabetes Database veri seti kullanılmıştır.

Veri seti 768 gözlem ve 8 giriş değişkeninden oluşmaktadır.

| Parametre | Açıklama |
|---|---|
| Pregnancies | Gebelik sayısı |
| Glucose | Plazma glukoz konsantrasyonu |
| Blood Pressure | Diyastolik kan basıncı |
| Skin Thickness | Triseps deri kıvrımı kalınlığı |
| Insulin | Serum insülin düzeyi |
| BMI | Vücut kitle indeksi |
| Diabetes Pedigree Function | Diyabet aile geçmişi skoru |
| Age | Yaş |
| Outcome | Diyabet sınıfı (0 veya 1) |

## Makine Öğrenmesi Modelleri

Projede iki farklı sınıflandırma algoritması kullanılmıştır:

### Random Forest

Birden fazla karar ağacının sonuçlarını birleştirerek sınıflandırma gerçekleştiren bir makine öğrenmesi algoritmasıdır.

### Logistic Regression

Bağımsız değişkenlerden yararlanarak ikili sınıflandırma gerçekleştiren istatistiksel bir makine öğrenmesi algoritmasıdır.

Modeller aşağıdaki performans metrikleri kullanılarak değerlendirilmiştir:

- Accuracy
- Precision
- Recall
- F1 Score

Random Forest modelinin elde edilen doğruluk oranı: %76.62

Model performans sonuçları `model_metrics.csv` dosyasında saklanmaktadır.

## Uygulama Özellikleri

### Ana Sayfa

Proje özeti, veri seti büyüklüğü, model performansı ve sistem özellikleri görüntülenmektedir.

### Diyabet Tahmini

Kullanıcı tarafından girilen sekiz biyolojik ve klinik parametre üzerinden makine öğrenmesi modeli ile sınıf tahmini gerçekleştirilmektedir.

Tahmin sınıfı ve pozitif sınıf olasılığı kullanıcıya sunulmaktadır.

### Tahmin Geçmişi

Gerçekleştirilen tahminler PostgreSQL veritabanında saklanmakta ve geçmiş kayıtlar görüntülenebilmektedir.

### İstatistikler

Tahmin sonuçları istatistiksel olarak analiz edilmekte ve grafiklerle görselleştirilmektedir.

### Model Performansı

Random Forest ve Logistic Regression algoritmalarının performans metrikleri karşılaştırılmaktadır.

### Veri Raporlama

Filtrelenen tahmin kayıtları CSV formatında dışa aktarılabilmektedir.

## Veritabanı Yapısı

Projede PostgreSQL ilişkisel veritabanı yönetim sistemi kullanılmıştır.

### diabetes_data

Makine öğrenmesi çalışmalarında kullanılan biyolojik ve klinik veri setini saklamaktadır.

### predictions

Kullanıcı tarafından gerçekleştirilen tahminleri saklamaktadır.

Bu tabloda giriş parametreleri, tahmin sınıfı, pozitif sınıf olasılığı, kullanılan model ve tahmin tarihi bulunmaktadır.

## Sistem Mimarisi

```text
Kullanıcı
    |
Streamlit Arayüzü
    |
Python Uygulaması
    |
Makine Öğrenmesi Modeli
    |
Tahmin Sonucu
    |
PostgreSQL Veritabanı
    |
İstatistikler ve Raporlama
```

## Proje Dosya Yapısı

```text
DiabetesPrediction/
|
|-- .streamlit/
|   |-- config.toml
|   |-- style.css
|
|-- screenshots/
|-- .env.example
|-- .gitignore
|-- app.py
|-- database.py
|-- data_analysis.py
|-- preprocessing.py
|-- train_model.py
|-- prediction.py
|-- import_data.py
|-- diabetes.csv
|-- random_forest.pkl
|-- logistic_regression.pkl
|-- model_metrics.csv
|-- requirements.txt
|-- schema.sql
|-- README.md
```

## Kurulum ve Çalıştırma

### 1. Sanal ortam oluşturma

```bash
python -m venv .venv
```

### 2. Sanal ortamı etkinleştirme (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Gerekli kütüphaneleri yükleme

```bash
python -m pip install -r requirements.txt
```

### 4. PostgreSQL veritabanını oluşturma

PostgreSQL üzerinde `diabetes_prediction` isimli bir veritabanı oluşturun.

Oluşturulan veritabanında `schema.sql` dosyasındaki SQL komutlarını çalıştırın.

### 5. Ortam değişkenlerini ayarlama

`.env.example` dosyasını kopyalayarak `.env` isimli yeni bir dosya oluşturun.

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=diabetes_prediction
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Veritabanı şifresini kendi PostgreSQL şifrenizle değiştirin.

### 6. Veri setini PostgreSQL'e aktarma

```bash
python import_data.py
```

### 7. Veritabanı bağlantısını kontrol etme

```bash
python database.py
```

### 8. Uygulamayı çalıştırma

```bash
python -m streamlit run app.py
```

Uygulamaya aşağıdaki adres üzerinden erişilebilir:

http://localhost:8501

## Uygulama Ekran Görüntüleri

Ekran görüntüleri screenshots klasöründe paylaşılacaktır.

## Projenin Sınırlılıkları

- Model sınırlı büyüklükte bir veri seti ile geliştirilmiştir.
- Veri seti belirli bir popülasyona ait kadın bireylerden oluşmaktadır.
- Model sonuçları tüm popülasyonlara genellenemez.
- Tahmin olasılıkları klinik olarak doğrulanmış hastalık riskleri değildir.
- Klinik kullanım için kapsamlı doğrulama çalışmalarına ihtiyaç duyulmaktadır.

## Gelecekte Yapılabilecek Geliştirmeler

- Daha geniş ve çeşitli sağlık veri setlerinin kullanılması.
- Yeni makine öğrenmesi algoritmalarının eklenmesi.
- Derin öğrenme modellerinin değerlendirilmesi.
- SHAP ile model kararlarının açıklanabilir hale getirilmesi.
- REST API entegrasyonu.
- Docker desteğinin eklenmesi.
- Kullanıcı giriş ve yetkilendirme sisteminin geliştirilmesi.

## Geliştirici

Muhammed Can Özkan

Bilgisayar Mühendisliği | Moleküler Biyoloji ve Genetik

## Yasal ve Tıbbi Uyarı

Bu proje eğitim ve araştırma amacıyla geliştirilmiştir. Tıbbi tanı, tedavi veya klinik karar verme aracı değildir.
## Uygulama Ekran Görüntüleri

### 1. Ana Sayfa
![Ana Sayfa](screenshots/home.png)

### 2. Diyabet Tahmin Formu
![Diyabet Tahmini](screenshots/prediction.png)

### 3. Negatif Tahmin Sonucu
![Negatif Tahmin](screenshots/negative_result.png)

### 4. Pozitif Tahmin Sonucu
![Pozitif Tahmin](screenshots/positive_result.png)

### 5. Tahmin Geçmişi
![Tahmin Geçmişi](screenshots/history.png)

### 6. İstatistikler
![İstatistikler](screenshots/statistics.png)

### 7. Model Performansı
![Model Performansı](screenshots/model_performance.png)

### 8. Proje Hakkında
![Proje Hakkında](screenshots/about.png)

### 9. PostgreSQL Veritabanı
![Veritabanı](screenshots/database.png)
## Docker ile PostgreSQL Kurulumu

Projenin veritabanı altyapısı Docker ve Docker Compose kullanılarak yapılandırılmıştır. PostgreSQL 17, bağımsız bir container içerisinde çalışmaktadır.

### Docker Özellikleri

- PostgreSQL 17
- Docker Compose
- Otomatik tablo oluşturma
- Docker Volume ile kalıcı veri depolama
- Ortam değişkenleri ile veritabanı bağlantısı
- 5434 numaralı yerel bağlantı portu

### 1. Ortam Değişkenlerinin Hazırlanması

`.env.example` dosyasını `.env` adıyla kopyalayın ve kendi veritabanı şifrenizi belirleyin.

### 2. PostgreSQL Container Başlatma

Docker Desktop uygulamasını başlatın.

```bash
docker compose up -d
```

### 3. Container Durumunu Kontrol Etme

```bash
docker ps
```

### 4. Veri Setini PostgreSQL'e Aktarma

Python bağımlılıklarını yükledikten sonra aşağıdaki komutu çalıştırın:

```bash
python import_data.py
```

Bu işlem 768 diyabet kaydını PostgreSQL veritabanına aktarır.

### 5. Streamlit Uygulamasını Başlatma

```bash
python -m streamlit run app.py
```

Uygulamaya http://localhost:8501 adresinden erişilebilir.

### 6. Docker Container'ı Durdurma

```bash
docker compose down
```

Veriler Docker Volume içerisinde kalıcı olarak saklanmaktadır.

## Docker Entegrasyonu Ekran Görüntüleri

### Docker Container

![Docker Container](screenshots/docker_container.png)

### PostgreSQL Tabloları ve Veri Kayıtları

![Docker Database](screenshots/docker_database.png)

### Tahmin Sonucunun Docker Veritabanına Kaydedilmesi

![Docker Prediction](screenshots/docker_prediction.png)
