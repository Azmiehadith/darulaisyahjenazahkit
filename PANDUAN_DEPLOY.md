# 🚀 PANDUAN DEPLOY APLIKASI DARUL AISYAH JENAZAH KIT

Ikuti langkah-langkah mudah di bawah untuk deploy aplikasi anda secara PERCUMA.

---

## 📋 APA YANG ANDA PERLUKAN

1. **Akaun GitHub** - https://github.com (untuk simpan kod)
2. **Akaun Render** - https://render.com (untuk backend)
3. **Akaun Vercel** - https://vercel.com (untuk frontend)
4. **Akaun MongoDB Atlas** - https://cloud.mongodb.com (sudah ada ✅)

---

## LANGKAH 1: MUAT NAIK KOD KE GITHUB

### 1.1 Cipta Repository Baru di GitHub

1. Pergi ke https://github.com
2. Log masuk ke akaun anda
3. Klik butang hijau **"New"** atau **"+"** di sebelah kanan atas
4. Masukkan maklumat:
   - **Repository name**: `darulaisyahjenazahkit`
   - **Description**: Aplikasi Pengurusan Jenazah
   - Pilih **Public**
   - ❌ JANGAN tick "Add a README file"
5. Klik **"Create repository"**

### 1.2 Salin URL Repository

Selepas create, anda akan nampak URL seperti:
```
https://github.com/USERNAME_ANDA/darulaisyahjenazahkit.git
```

**SALIN URL INI** dan beritahu saya.

---

## LANGKAH 2: DEPLOY BACKEND KE RENDER

### 2.1 Daftar/Log Masuk Render

1. Pergi ke https://render.com
2. Klik **"Get Started for Free"**
3. Log masuk menggunakan **GitHub** (lebih mudah)

### 2.2 Cipta Web Service Baru

1. Klik **"New +"** → **"Web Service"**
2. Pilih **"Build and deploy from a Git repository"**
3. Klik **"Connect"** pada repository `darulaisyahjenazahkit`
4. Masukkan tetapan berikut:

| Setting | Value |
|---------|-------|
| **Name** | darulaisyah-backend |
| **Region** | Singapore |
| **Branch** | main |
| **Root Directory** | backend |
| **Runtime** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn server:app --host 0.0.0.0 --port $PORT` |

### 2.3 Tambah Environment Variables

Scroll ke bawah, klik **"Advanced"** → **"Add Environment Variable"**:

| Key | Value |
|-----|-------|
| `MONGO_URL` | `mongodb+srv://azmiehadith_db_user:Az691226%23@darulaisyahjenazahkit.m8uk8yj.mongodb.net/?retryWrites=true&w=majority&appName=darulaisyahjenazahkit` |
| `DB_NAME` | `darulaisyahjenazahkit` |
| `CORS_ORIGINS` | `*` |
| `EMERGENT_LLM_KEY` | `sk-emergent-2A0A52cD27495Bc03B` |

5. Pilih **"Free"** plan
6. Klik **"Create Web Service"**

⏳ Tunggu 5-10 minit untuk deploy selesai.

**SALIN URL BACKEND** yang diberikan (contoh: `https://darulaisyah-backend.onrender.com`)

---

## LANGKAH 3: DEPLOY FRONTEND KE VERCEL

### 3.1 Daftar/Log Masuk Vercel

1. Pergi ke https://vercel.com
2. Klik **"Start Deploying"**
3. Log masuk menggunakan **GitHub**

### 3.2 Import Project

1. Klik **"Add New..."** → **"Project"**
2. Cari dan klik **"Import"** pada `darulaisyahjenazahkit`

### 3.3 Configure Project

1. **Framework Preset**: Create React App
2. **Root Directory**: Klik **"Edit"** → pilih `frontend`
3. Expand **"Environment Variables"**:

| Key | Value |
|-----|-------|
| `REACT_APP_BACKEND_URL` | `https://darulaisyah-backend.onrender.com` (URL dari Render) |

4. Klik **"Deploy"**

⏳ Tunggu 2-3 minit.

---

## ✅ SELESAI!

Selepas deploy selesai, Vercel akan berikan URL seperti:
```
https://darulaisyahjenazahkit.vercel.app
```

🎉 **TAHNIAH!** Aplikasi anda kini boleh diakses dari mana-mana sahaja termasuk telefon bimbit!

---

## ❓ MASALAH BIASA

### Backend tidak berfungsi?
- Pastikan semua Environment Variables dimasukkan dengan betul
- Semak Render logs untuk error

### Frontend tidak load data?
- Pastikan `REACT_APP_BACKEND_URL` adalah URL Render yang betul
- Pastikan tiada `/` di hujung URL

### Chatbot tidak berfungsi?
- Pastikan `EMERGENT_LLM_KEY` dimasukkan di Render

---

## 📞 BANTUAN

Jika ada masalah, sila beritahu saya dengan:
1. Screenshot error
2. URL yang anda cuba akses
3. Langkah mana yang anda stuck
