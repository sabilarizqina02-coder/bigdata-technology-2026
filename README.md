---

Big Data Technology – Praktikum 1

**Track: Spark + Cloud (Industry Ready)**
Prodi Teknologi Informasi – UIN Antasari
Lecturer: Muhayat, M.IT

---

## Deskripsi Project

Project ini merupakan implementasi Praktikum 1 mata kuliah **Big Data Technology** yang berfokus pada:

- Setup environment profesional
- Instalasi dan pengujian PySpark
- Integrasi MongoDB Atlas (Cloud Database)
- Struktur project standar industri
- Git & GitHub workflow
- Menjalankan Spark job sederhana

Praktikum ini membangun fondasi workflow seorang **Data Engineer modern**.

---

## Tujuan Praktikum

Setelah menyelesaikan project ini, mahasiswa mampu:

- Menggunakan VS Code sebagai development environment
- Menggunakan PowerShell sebagai terminal utama
- Menginstal dan menjalankan PySpark
- Membuat dan mengelola MongoDB Atlas cluster
- Menghubungkan Python ke MongoDB (pymongo)
- Menggunakan Git untuk version control
- Menjalankan Spark job sederhana

---

## Arsitektur Sederhana

Local Development
↓
PySpark Processing Engine
↓
MongoDB Atlas (Cloud Database)
↓
GitHub Version Control

Pendekatan ini mencerminkan arsitektur dasar industri berbasis cloud.

---

## Technology Stack

- Python 3.10+
- PySpark
- MongoDB Atlas (M0 Free Tier)
- pymongo
- VS Code
- PowerShell
- Git & GitHub

---

## Struktur Project

```
bigdata-project/
│
├── data/
├── cloud_storage/
├── scripts/
│   ├── simple_job.py
│   └── test_mongo.py
├── notebooks/
├── reports/
├── requirements.txt
└── README.md
```

---

## Setup & Instalasi

### 1️⃣ Install Dependency

```bash
pip install pyspark
pip install pymongo
```

Atau gunakan:

```bash
pip install -r requirements.txt
```

---

### 2️⃣ Test PySpark

Masuk ke Python:

```bash
python
```

```python
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("TestSpark").getOrCreate()
print("Spark berhasil dijalankan!")
```

Jika tidak ada error → berhasil.

---

### 3️⃣ Test MongoDB Connection

File: `scripts/test_mongo.py`

```python
from pymongo import MongoClient

uri = "YOUR_CONNECTION_STRING"
try:
    client = MongoClient(uri)
    print("Koneksi berhasil!")
    print(client.list_database_names())
except Exception as e:
    print("Koneksi gagal:", e)
```

Jalankan:

```bash
python scripts/test_mongo.py
```

---

## Menjalankan Spark Job

File: `scripts/simple_job.py`

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SimpleJob") \
    .getOrCreate()

data = [("A", 10), ("B", 20), ("A", 30)]
columns = ["category", "value"]

df = spark.createDataFrame(data, columns)
df.groupBy("category").sum("value").show()

spark.stop()
```

Jalankan:

```bash
python scripts/simple_job.py
```

Output yang diharapkan:

```
+--------+----------+
|category|sum(value)|
+--------+----------+
|       A|        40|
|       B|        20|
+--------+----------+
```

---

## MongoDB Atlas Configuration

- Cluster: M0 Free Tier
- Provider: AWS
- Region: Singapore
- Status: ACTIVE
- Network Access: 0.0.0.0/0
- Database User: dibuat melalui Database Access

---

## Git Workflow

Inisialisasi Git:

```bash
git init
git add .
git commit -m "initial project setup"
```

Push ke GitHub:

```bash
git remote add origin <repository_url>
git branch -M main
git push -u origin main
```

---

## Output Wajib

- Screenshot Spark berjalan
- Screenshot MongoDB Cluster ACTIVE
- Link GitHub repository (public)
- Screenshot file `simple_job.py`
- Screenshot hasil eksekusi Spark

---

## Checklist Validasi

| Item          | Valid Jika                 |
| ------------- | -------------------------- |
| Spark         | Tidak ada error merah      |
| MongoDB       | Status ACTIVE              |
| GitHub        | Repo public & bisa diakses |
| simple_job.py | Kode lengkap               |
| Output Spark  | Tabel agregasi muncul      |

---

## Insight

Praktikum ini bukan tentang analitik data.
Ini tentang membangun:

- Lingkungan kerja Data Engineer
- Cloud database integration
- Version control workflow
- Distributed processing mindset

Ini adalah fondasi menuju:

- ETL Pipeline
- Data Warehouse
- Streaming
- Machine Learning

---
