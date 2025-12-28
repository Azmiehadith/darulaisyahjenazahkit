# 🚀 PANDUAN DEPLOYMENT PERCUMA JENAZAHKUSUNNAH

## Platform yang Digunakan (100% PERCUMA):
- **Frontend**: Vercel (percuma selamanya)
- **Backend**: Render (free tier)
- **Database**: MongoDB Atlas (free tier 512MB)

---

## 📋 LANGKAH DEPLOYMENT

### PERSIAPAN AWAL

#### 1. Buat Akaun (Percuma)

**A) Vercel Account:**
- Pergi ke: https://vercel.com/signup
- Sign up dengan GitHub/Google
- Percuma selamanya untuk personal projects

**B) Render Account:**
- Pergi ke: https://render.com/register
- Sign up dengan GitHub/Google
- Free tier: 750 hours/bulan (cukup untuk 24/7)

**C) MongoDB Atlas:**
- Pergi ke: https://www.mongodb.com/cloud/atlas/register
- Sign up percuma
- Free tier: 512MB storage (cukup untuk ribuan data)

**D) GitHub Account:**
- Pergi ke: https://github.com/signup
- Sign up percuma
- Untuk simpan code

---

### BAHAGIAN 1: SETUP DATABASE (MongoDB Atlas)

1. **Login ke MongoDB Atlas**: https://cloud.mongodb.com

2. **Buat Cluster Baru:**
   - Klik "Build a Database"
   - Pilih "FREE" (M0 Sandbox)
   - Pilih region: **Singapore** (paling dekat)
   - Klik "Create Cluster"

3. **Buat Database User:**
   - Klik "Database Access" (sidebar)
   - Klik "Add New Database User"
   - Username: `jenazah_admin`
   - Password: (buat password kuat, simpan!)
   - Database User Privileges: "Read and write to any database"
   - Klik "Add User"

4. **Whitelist IP Address:**
   - Klik "Network Access" (sidebar)
   - Klik "Add IP Address"
   - Pilih "Allow Access from Anywhere" (0.0.0.0/0)
   - Klik "Confirm"

5. **Dapatkan Connection String:**
   - Klik "Database" (sidebar)
   - Klik "Connect" pada cluster anda
   - Pilih "Connect your application"
   - Copy connection string:
   ```
   mongodb+srv://jenazah_admin:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
   - **Gantikan `<password>` dengan password sebenar!**
   - **SIMPAN STRING INI** - akan guna nanti

---

### BAHAGIAN 2: PUSH CODE KE GITHUB

1. **Buat Repository Baru di GitHub:**
   - Pergi ke: https://github.com/new
   - Repository name: `darulaisyahjenazahkit`
   - Description: "Aplikasi Pengurusan Jenazah Islam"
   - Pilih **Public**
   - Klik "Create repository"

2. **Push Code ke GitHub:**
   
   Buka terminal/command prompt di folder `/app` dan jalankan:

   ```bash
   # Initialize git
   git init
   git add .
   git commit -m "Initial commit - Darul Aisyah Jenazah Kit"

   # Link ke GitHub (ganti USERNAME dengan username GitHub anda)
   git remote add origin https://github.com/USERNAME/darulaisyahjenazahkit.git
   git branch -M main
   git push -u origin main
   ```

   **Atau guna GitHub Desktop (lebih mudah):**
   - Download: https://desktop.github.com
   - Login dengan akaun GitHub
   - File → Add Local Repository
   - Pilih folder `/app`
   - Commit semua changes
   - Publish repository

---

### BAHAGIAN 3: DEPLOY BACKEND KE RENDER

1. **Login ke Render**: https://dashboard.render.com

2. **Buat Web Service Baru:**
   - Klik "New +" → "Web Service"
   - Connect GitHub account
   - Pilih repository: `darulaisyahjenazahkit`
   - Klik "Connect"

3. **Configure Service:**
   - **Name**: `darulaisyahjenazahkit-backend`
   - **Region**: Singapore
   - **Branch**: main
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn server:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free

4. **Tambah Environment Variables:**
   
   Klik "Advanced" → "Add Environment Variable"
   
   Tambah yang berikut:
   ```
   MONGO_URL = mongodb+srv://jenazah_admin:PASSWORD@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   DB_NAME = darulaisyahjenazahkit
   CORS_ORIGINS = *
   EMERGENT_LLM_KEY = sk-emergent-2A0A52cD27495Bc03B
   ```
   
   **PENTING**: Gantikan `MONGO_URL` dengan connection string dari MongoDB Atlas!

5. **Deploy:**
   - Klik "Create Web Service"
   - Tunggu 5-10 minit untuk deployment
   - Selepas siap, anda akan dapat URL: `https://darulaisyahjenazahkit-backend.onrender.com`
   - **SIMPAN URL INI!**

6. **Test Backend:**
   - Buka: `https://darulaisyahjenazahkit-backend.onrender.com/api/`
   - Patut dapat response JSON

7. **Seed Database:**
   ```bash
   curl -X POST https://darulaisyahjenazahkit-backend.onrender.com/api/seed
   ```

---

### BAHAGIAN 4: DEPLOY FRONTEND KE VERCEL

1. **Update Frontend .env:**
   
   Edit `/app/frontend/.env`:
   ```
   REACT_APP_BACKEND_URL=https://darulaisyahjenazahkit-backend.onrender.com
   ```
   
   **Gantikan dengan URL backend dari Render!**

2. **Commit & Push Changes:**
   ```bash
   git add .
   git commit -m "Update backend URL for production"
   git push origin main
   ```

3. **Login ke Vercel**: https://vercel.com/login

4. **Import Project:**
   - Klik "Add New" → "Project"
   - Import dari GitHub
   - Pilih repository: `darulaisyahjenazahkit`
   - Klik "Import"

5. **Configure Project:**
   - **Framework Preset**: Create React App
   - **Root Directory**: `frontend`
   - **Build Command**: `yarn build` (default)
   - **Output Directory**: `build` (default)
   - **Install Command**: `yarn install` (default)

6. **Environment Variables:**
   
   Tambah:
   ```
   REACT_APP_BACKEND_URL = https://darulaisyahjenazahkit-backend.onrender.com
   ```

7. **Deploy:**
   - Klik "Deploy"
   - Tunggu 2-5 minit
   - Selepas siap, dapat URL: `https://darulaisyahjenazahkit.vercel.app`

---

## 🎉 SIAP! APLIKASI SUDAH LIVE!

**URL Production:**
- Frontend: `https://darulaisyahjenazahkit.vercel.app`
- Backend: `https://darulaisyahjenazahkit-backend.onrender.com`

**Test di telefon Android:**
1. Buka browser (Chrome/Firefox)
2. Pergi ke URL frontend
3. Aplikasi patut berfungsi!
4. Add to Home Screen untuk mudah access

---

## 🔧 CUSTOM DOMAIN (OPTIONAL)

### Jika nak domain sendiri (darulaisyahjenazahkit.com):

1. **Beli Domain:**
   - Exabytes.my (RM30-50/tahun)
   - GoDaddy, Namecheap

2. **Link Domain ke Vercel:**
   - Vercel Dashboard → Project Settings → Domains
   - Add domain: `darulaisyahjenazahkit.com`
   - Update DNS records (Vercel akan bagi instructions)

---

## 📱 UPDATE APLIKASI (CARA MUDAH)

**Bila nak update aplikasi:**

1. Edit code di local
2. Push ke GitHub:
   ```bash
   git add .
   git commit -m "Update feature"
   git push origin main
   ```
3. **Auto deploy!** - Vercel & Render auto detect dan deploy
4. Tunggu 2-10 minit
5. Changes akan live!

---

## 💰 KOS BULANAN

- Frontend (Vercel): **RM 0** (percuma selamanya)
- Backend (Render): **RM 0** (free tier 750 jam/bulan)
- Database (MongoDB): **RM 0** (free tier 512MB)
- **TOTAL: RM 0** 🎉

**Limitations Free Tier:**
- Render: Backend akan sleep selepas 15 minit tidak guna (cold start 30-60 saat)
- MongoDB: 512MB storage (~50,000 documents)
- Vercel: Unlimited bandwidth (fair use)

**Jika trafik tinggi, boleh upgrade:**
- Render Pro: USD 7/bulan (always on, no sleep)
- MongoDB: USD 9/bulan (2GB storage)
- Vercel: Percuma untuk unlimited traffic

---

## 🆘 TROUBLESHOOTING

**1. Backend error selepas deploy:**
- Check logs di Render dashboard
- Pastikan MONGO_URL betul
- Pastikan semua environment variables ada

**2. Frontend tidak connect ke backend:**
- Check REACT_APP_BACKEND_URL dalam .env
- Pastikan ada `/api` prefix untuk semua API calls
- Check CORS settings di backend

**3. Database connection error:**
- Check MongoDB Atlas whitelist (allow 0.0.0.0/0)
- Check username/password dalam connection string
- Test connection string di MongoDB Compass

**4. Render backend sleep/slow:**
- Free tier sleep after 15 min inactive
- First request selepas sleep akan ambil 30-60 saat
- Solution: Upgrade to Render Pro (USD 7/month) untuk always-on

---

## 📞 BANTUAN

Jika ada masalah:
1. Check documentation platform (Vercel/Render/MongoDB)
2. Google error messages
3. Hubungi Encik Azmi Hadith untuk technical support

---

**Semoga berjaya! 🚀**
**Aplikasi Darul Aisyah Jenazah Kit akan accessible dari seluruh dunia!**