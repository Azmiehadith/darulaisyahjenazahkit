# 🚀 CARA DEPLOY CEPAT (15 MINIT)

## RINGKASAN PANTAS:

### 1. SETUP AKAUN (5 minit)
- Vercel: https://vercel.com/signup
- Render: https://render.com/register  
- MongoDB: https://mongodb.com/cloud/atlas/register
- GitHub: https://github.com/signup

### 2. MONGODB ATLAS (3 minit)
1. Buat cluster FREE
2. Buat user + password
3. Whitelist IP: 0.0.0.0/0
4. Copy connection string
5. Simpan untuk nanti!

### 3. GITHUB (2 minit)
1. Buat repo baru: "darulaisyahjenazahkit"
2. Push code:
```bash
cd /app
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/darulaisyahjenazahkit.git
git push -u origin main
```

### 4. RENDER - BACKEND (3 minit)
1. New Web Service
2. Connect GitHub repo
3. Settings:
   - Root: backend
   - Build: pip install -r requirements.txt
   - Start: uvicorn server:app --host 0.0.0.0 --port $PORT
4. Environment Variables:
   - MONGO_URL (dari MongoDB)
   - DB_NAME=darulaisyahjenazahkit
   - CORS_ORIGINS=*
   - EMERGENT_LLM_KEY=sk-emergent-2A0A52cD27495Bc03B
5. Deploy!
6. Seed database:
```bash
curl -X POST https://YOUR-BACKEND-URL.onrender.com/api/seed
```

### 5. UPDATE FRONTEND .env (1 minit)
Edit `/app/frontend/.env`:
```
REACT_APP_BACKEND_URL=https://YOUR-BACKEND-URL.onrender.com
```

Push to GitHub:
```bash
git add .
git commit -m "Update backend URL"
git push
```

### 6. VERCEL - FRONTEND (2 minit)
1. Import GitHub repo
2. Root directory: frontend
3. Framework: Create React App
4. Environment variable:
   - REACT_APP_BACKEND_URL=https://YOUR-BACKEND-URL.onrender.com
5. Deploy!

## ✅ SIAP!

URL: https://darulaisyahjenazahkit.vercel.app

Cuba buka di telefon Android sekarang!
