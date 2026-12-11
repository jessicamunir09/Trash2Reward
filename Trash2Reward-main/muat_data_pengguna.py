import json
import os

nama_file = "data_pengguna.json"

def muat_data_pengguna():
    if not os.path.exists(nama_file):
        print(f"File {nama_file} tidak ditemukan!")
        return {}

    try:
        with open(nama_file, "r", encoding = "utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print(f"File {nama_file} tidak dalam format JSON yang valid!")
        return {}