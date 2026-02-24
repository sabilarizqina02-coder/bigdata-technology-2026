from pymongo import MongoClient

uri = "mongodb+srv://sabila:sabila123@cluster0.sqro10q.mongodb.net/?appName=Cluster0"

try:
    client = MongoClient(uri)
    print("Koneksi berhasil!")
    print(client.list_database_names())
except Exception as e:
    print("Koneksi gagal:", e)