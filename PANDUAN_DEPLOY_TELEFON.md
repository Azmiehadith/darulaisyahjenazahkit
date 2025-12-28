# 📱 CARA DEPLOY SUPAYA BOLEH BUKA DI TELEFON ANDROID

## ❓ KENAPA TAK BOLEH BUKA SEKARANG?

URL sekarang (`janazahkit.preview.emergentagent.com`) adalah untuk **DEVELOPMENT** sahaja.
Ia tidak boleh diakses dari telefon atau rangkaian luar.

## ✅ PENYELESAIAN: DEPLOY KE INTERNET!

Saya dah sediakan **3 CARA MUDAH** untuk deploy **100% PERCUMA**:

---

## 🎯 CARA 1: PALING MUDAH (GUNA GITHUB DESKTOP)

**Masa: 15-20 minit | Percuma selamanya**

### Apa Yang Perlu:
1. ✅ Akaun GitHub (percuma)
2. ✅ Akaun Vercel (percuma)
3. ✅ Akaun Render (percuma)
4. ✅ Akaun MongoDB Atlas (percuma)

### Langkah Demi Langkah:

#### STEP 1: BUAT AKAUN (5 minit)

**A) GitHub** - untuk simpan code
- Pergi: https://github.com/signup
- Sign up dengan email
- Verify email
- ✅ Siap!

**B) Vercel** - untuk frontend (website)
- Pergi: https://vercel.com/signup
- Sign up guna akaun GitHub yang baru dibuat
- ✅ Siap!

**C) Render** - untuk backend (database & API)
- Pergi: https://render.com/register
- Sign up guna GitHub
- ✅ Siap!

**D) MongoDB Atlas** - untuk database
- Pergi: https://www.mongodb.com/cloud/atlas/register
- Sign up dengan email
- ✅ Siap!

---

#### STEP 2: SETUP MONGODB (5 minit)

1. **Login MongoDB Atlas**: https://cloud.mongodb.com

2. **Buat Database:**
   - Klik "Build a Database"
   - Pilih "FREE" (M0 Sandbox)
   - Region: **Singapore**
   - Klik "Create"

3. **Buat User:**
   - Sidebar: "Database Access"
   - "Add New Database User"
   - Username: `jenazah_admin`
   - Password: (buat password kuat, **SIMPAN!**)
   - Klik "Add User"

4. **Allow Access:**
   - Sidebar: "Network Access"
   - "Add IP Address"
   - Pilih "Allow Access from Anywhere"
   - Klik "Confirm"

5. **Copy Connection String:**
   - Sidebar: "Database"
   - Klik "Connect"
   - "Connect your application"
   - Copy string yang macam ni:
   ```
   mongodb+srv://jenazah_admin:PASSWORD@cluster0.xxxxx.mongodb.net/
   ```
   - **GANTIKAN `PASSWORD` dengan password sebenar!**
   - **SIMPAN STRING INI BAIK-BAIK!**

---

#### STEP 3: PUSH KE GITHUB (5 minit)

**Cara Mudah - Guna GitHub Desktop:**

1. **Download GitHub Desktop:**
   - https://desktop.github.com
   - Install & login dengan akaun GitHub

2. **Add Repository:**
   - File → Add Local Repository
   - Pilih folder: `/app` (folder aplikasi ini)
   - Klik "Create Repository"

3. **Commit Changes:**
   - Tulis message: "Darul Aisyah Jenazah Kit - Initial Release"
   - Klik "Commit to main"

4. **Publish:**
   - Klik "Publish repository"
   - Name: `darulaisyahjenazahkit`
   - Uncheck "Keep this code private"
   - Klik "Publish Repository"

✅ Code sekarang ada di GitHub!

---

#### STEP 4: DEPLOY BACKEND (5 minit)

1. **Login Render**: https://dashboard.render.com

2. **New Web Service:**
   - Klik "New +" → "Web Service"
   - Connect GitHub
   - Pilih repo: `darulaisyahjenazahkit`

3. **Configure:**
   - Name: `darulaisyahjenazahkit-backend`
   - Region: Singapore
   - Branch: main
   - Root Directory: `backend`
   - Runtime: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn server:app --host 0.0.0.0 --port $PORT`
   - Instance Type: **Free**

4. **Environment Variables:**
   
   Klik "Advanced" → Add:
   
   | Key | Value |
   |-----|-------|
   | MONGO_URL | (paste connection string dari Step 2) |
   | DB_NAME | darulaisyahjenazahkit |
   | CORS_ORIGINS | * |
   | EMERGENT_LLM_KEY | sk-emergent-2A0A52cD27495Bc03B |

5. **Create Web Service**
   - Tunggu 5-10 minit
   - Dapat URL: `https://darulaisyahjenazahkit-backend.onrender.com`
   - **COPY URL INI!**

6. **Seed Database:**
   
   Buka browser, masuk:
   ```
   https://darulaisyahjenazahkit-backend.onrender.com/api/seed
   ```
   
   Atau guna terminal:
   ```bash
   curl -X POST https://darulaisyahjenazahkit-backend.onrender.com/api/seed
   ```

---

#### STEP 5: DEPLOY FRONTEND (5 minit)

1. **Update Backend URL:**
   
   Edit file: `/app/frontend/.env`
   
   Gantikan dengan:
   ```
   REACT_APP_BACKEND_URL=https://darulaisyahjenazahkit-backend.onrender.com
   ```
   
   (Guna URL dari Step 4!)

2. **Push Update ke GitHub:**
   
   Di GitHub Desktop:
   - Tulis message: "Update backend URL"
   - Commit & Push

3. **Login Vercel**: https://vercel.com

4. **Import Project:**
   - "Add New" → "Project"
   - Import dari GitHub
   - Pilih: `darulaisyahjenazahkit`

5. **Configure:**
   - Framework: Create React App
   - Root Directory: `frontend`
   - Build Command: `yarn build`
   - Output Directory: `build`

6. **Environment Variable:**
   
   Add:
   ```
   REACT_APP_BACKEND_URL = https://darulaisyahjenazahkit-backend.onrender.com
   ```

7. **Deploy!**
   - Tunggu 2-5 minit
   - Dapat URL: `https://darulaisyahjenazahkit.vercel.app`

---

## 🎉 SIAP! BUKA DI TELEFON SEKARANG!

**URL Production:**
```
https://darulaisyahjenazahkit.vercel.app
```

**Cara test:**
1. Buka Chrome/Firefox di Android
2. Pergi ke URL di atas
3. SEKARANG BOLEH BUKA! 🎊
4. Klik Menu (⋮) → "Add to Home screen"
5. Icon Darul Aisyah Jenazah Kit akan ada di home screen!

---

## 💰 KOS

**SEMUA 100% PERCUMA:**
- Vercel: ✅ Percuma selamanya
- Render: ✅ Free tier (750 hours/bulan - cukup untuk 24/7)
- MongoDB: ✅ Free tier (512MB - cukup untuk ribuan data)

**TOTAL: RM 0 / bulan** 🎉

---

## 🔄 CARA UPDATE APLIKASI

Bila nak update content/features:

1. Edit code di computer
2. GitHub Desktop:
   - Commit changes
   - Push to GitHub
3. **AUTO DEPLOY!** Vercel & Render akan auto update
4. Tunggu 5-10 minit
5. ✅ Changes live!

---

## 📞 PERLUKAN BANTUAN?

**File Rujukan:**
- `README_DEPLOYMENT.md` - Panduan lengkap dan detail
- `DEPLOY_CEPAT.md` - Ringkasan super cepat

**Jika ada masalah:**
1. Baca troubleshooting section
2. Check logs di Render/Vercel dashboard
3. Google error message
4. Tanya di community forums

**Atau hubungi:**
- Encik Azmi Hadith
- 010-935 1415 / 014-911 1415

---

## 🎯 CHECKLIST

Gunakan checklist ini untuk pastikan semua steps siap:

- [ ] Buat akaun GitHub
- [ ] Buat akaun Vercel
- [ ] Buat akaun Render
- [ ] Buat akaun MongoDB Atlas
- [ ] Setup MongoDB cluster & user
- [ ] Copy MongoDB connection string
- [ ] Download GitHub Desktop
- [ ] Push code ke GitHub
- [ ] Deploy backend ke Render
- [ ] Seed database
- [ ] Update frontend .env
- [ ] Deploy frontend ke Vercel
- [ ] Test URL di telefon Android
- [ ] Add to Home screen
- [ ] ✅ SIAP!

---

**Selamat berjaya! Aplikasi akan boleh diakses dari mana-mana selepas deploy! 🚀**
