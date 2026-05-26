
## Soal Ai Engineer Junior

**Technical Test 60 Menit (Junior AI Engineer)**

---

Struktur proyek ini menyediakan kerangka kerja minimal yang fungsional untuk mengerjakan Tugas 1 (data cleaning) dan Tugas 2 (FastAPI endpoint).

### Struktur Folder

```
soal-ai-engineer-junior/
  app/
    __init__.py
    data.py
    llm.py
    main.py
    preprocess.py
    schemas.py
  raw_db.json
  tests/
    conftest.py
    test_api.py
    test_preprocess.py
  pytest.ini
  requirements.txt
  solution.py
  readme.md
```

### Setup Environment (Windows / PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Menjalankan (Tugas 1)

Menjalankan output hasil pembersihan data:

```powershell
python solution.py
```

Kode yang dikerjakan kandidat: `preprocess_db_data` ada di [preprocess.py](file:///d:/Projects/soal-ai-engineer-junior/app/preprocess.py).
Sumber data mentah untuk latihan ada di [raw_db.json](file:///d:/Projects/soal-ai-engineer-junior/raw_db.json) dan dibaca oleh [data.py](file:///d:/Projects/soal-ai-engineer-junior/app/data.py) menjadi `RAW_DB_DATA`.

### Menjalankan API (Tugas 2)

```powershell
uvicorn app.main:app --reload
```

Contoh request:

```powershell
curl -X POST "http://127.0.0.1:8000/tanya-chatbot" -H "Content-Type: application/json" -d "{\"pertanyaan\":\"Berapa hari cuti setahun?\"}"
```

Endpoint: [main.py](file:///d:/Projects/soal-ai-engineer-junior/app/main.py)

### Testing

```powershell
pytest
```

Test akan gagal sampai kandidat menyelesaikan implementasi Tugas 1 & 2. Setelah selesai, test mencakup:
- Data korup tidak membuat program crash
- Record dengan `Isi = null/None` dibuang
- Normalisasi `SOP_Kategori` (strip)
- `word_count` sesuai ekspektasi
- Endpoint `/tanya-chatbot` menerima input valid dan menolak input whitespace

### Error Handling (Dasar)

- Parsing JSON korup harus di-skip aman di [preprocess.py](file:///d:/Projects/soal-ai-engineer-junior/app/preprocess.py).
- Validasi request dilakukan oleh Pydantic model di [schemas.py](file:///d:/Projects/soal-ai-engineer-junior/app/schemas.py).
- Request `pertanyaan` whitespace harus ditolak (HTTP 400) di [main.py](file:///d:/Projects/soal-ai-engineer-junior/app/main.py).

### Pengembangan Lanjutan

- Integrasi LLM sungguhan dapat diimplementasikan dengan mengganti isi fungsi `generate_answer(...)` di [llm.py](file:///d:/Projects/soal-ai-engineer-junior/app/llm.py) tanpa mengubah kontrak endpoint.
- Jika dataset berubah (mis. dari DB sungguhan), cukup ganti sumber data di [data.py](file:///d:/Projects/soal-ai-engineer-junior/app/data.py) atau buat adaptor baru yang menghasilkan format list seperti `RAW_DB_DATA`.

## 📄 LEMBAR SOAL KANDIDAT

```python
"""
TECHNICAL TEST: JUNIOR AI ENGINEER (WAKTU: 60 MENIT)
===================================================
Aturan Main:
1. Anda DIPERBOLEHKAN menggunakan AI Platform (ChatGPT/Claude/Copilot) sebagai asisten.
2. Anda harus bisa menjelaskan baris kode yang Anda tulis saat sesi review.
3. Gunakan Google Colab, Replit, atau IDE lokal Anda untuk mengerjakan.

KONTEKS STUDI KASUS:
Perusahaan baru saja menarik data mentah dari database SQL (kolom `json_payload` bertipe TEXT/JSON). 
Data ini berisi potongan dokumen SOP Perusahaan yang rencananya akan dibaca oleh AI Chatbot.
Namun, data tersebut masih kotor, korup, dan tidak terstruktur.

CARA MENGERJAKAN (di repo ini):
- Implementasi Tugas 1 dikerjakan di file: app/preprocess.py
- Implementasi Tugas 2 dikerjakan di file: app/main.py
- Data mentah tersedia di file: raw_db.json (root project) dan bisa diakses lewat RAW_DB_DATA (app/data.py)
"""

# DATA MENTAH DARI DATABASE (Jangan diubah):
# Data mentah disediakan oleh repo di file `raw_db.json` (lihat root project).
# Untuk mempermudah pemahaman format, berikut contoh subset (jangan diubah):
raw_db_data = [
    {"id": 101, "json_payload": '{"user": "Budi", "SOP_Kategori": "Cuti", "Isi": "Karyawan berhak cuti 12 hari setahun."}'},
    {"id": 102, "json_payload": '{"user": "Siti", "SOP_Kategori": "  Lembur ", "Isi": "Lembur akhir pekan dibayar 2x lipat."}'},
    {"id": 103, "json_payload": '{"user": "Andi", "SOP_Kategori": "Resign", "Isi": null}'},
    {"id": 104, "json_payload": "KORUP_DATA_BUKAN_JSON_AA123"},
]

# =====================================================================
# TUGAS 1: DATA CLEANING & NORMALIZATION (30 Menit)
# =====================================================================
# Buatlah sebuah fungsi bernama `preprocess_db_data(data)` yang menerima input `raw_db_data`.
# Fungsi ini harus mengembalikan LIST OF DICTIONARY baru yang bersih dengan kriteria:
# 1. Melakukan parsing string JSON menjadi objek Python (Gunakan try-except agar id 104 tidak bikin error).
# 2. Membersihkan spasi berlebih (whitespace stripping) pada nilai "SOP_Kategori".
# 3. Membuang data yang field "Isi"-nya bernilai null/None (seperti id 103).
# 4. Tambahkan kolom baru bernama "word_count" menggunakan List Comprehension untuk menghitung jumlah kata pada field "Isi".


# =====================================================================
# TUGAS 2: BACKEND API INTEGRATION LOGIC (30 Menit)
# =====================================================================
# Menggunakan framework FastAPI, buatlah sebuah endpoint POST bernama `/tanya-chatbot`.
# Endpoint ini menerima input JSON: `{"pertanyaan": "string"}`.
# Di dalam endpoint ini, gabungkan (inject) seluruh teks dari field "Isi" yang sudah bersih 
# dari Tugas 1 menjadi sebuah 'Konteks'.
#
# Susunlah sebuah Prompt System yang memaksa AI (seperti GPT/Claude) agar HANYA menjawab 
# berdasarkan konteks tersebut. (Cukup tulis struktur kodenya / pseudo-code pemicuan API-nya).

