#!/bin/bash

echo "=================================================="
echo "   JENAZAHKUSUNNAH - DEPLOYMENT SETUP"
echo "=================================================="
echo ""

# Create .gitignore if not exists
if [ ! -f /app/.gitignore ]; then
    echo "Creating .gitignore..."
    cat > /app/.gitignore << 'EOF'
# Dependencies
node_modules/
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
.venv/

# Environment variables
.env.local
.env.development.local
.env.test.local
.env.production.local

# Build outputs
build/
dist/
*.egg-info/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Testing
coverage/
.pytest_cache/

# Misc
.emergent/
EOF
fi

echo "✓ .gitignore created"

# Create production env template
echo ""
echo "Creating environment templates..."

cat > /app/frontend/.env.production.template << 'EOF'
# GANTIKAN dengan URL backend production dari Render
REACT_APP_BACKEND_URL=https://jenazahkusunnah-backend.onrender.com
EOF

cat > /app/backend/.env.production.template << 'EOF'
# MongoDB Connection String dari MongoDB Atlas
MONGO_URL=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority

# Database Name
DB_NAME=jenazahkusunnah

# CORS Origins - gunakan * untuk allow semua
CORS_ORIGINS=*

# Emergent LLM Key untuk AI Chatbot
EMERGENT_LLM_KEY=sk-emergent-2A0A52cD27495Bc03B
EOF

echo "✓ Environment templates created"

# Create deployment guide in Malay
cat > /app/DEPLOY_CEPAT.md << 'EOF'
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
1. Buat repo baru: "jenazahkusunnah"
2. Push code:
```bash
cd /app
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/jenazahkusunnah.git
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
   - DB_NAME=jenazahkusunnah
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

URL: https://jenazahkusunnah.vercel.app

Cuba buka di telefon Android sekarang!
EOF

echo "✓ Quick deploy guide created"

echo ""
echo "=================================================="
echo "✅ DEPLOYMENT SETUP COMPLETE!"
echo "=================================================="
echo ""
echo "📚 Documentation created:"
echo "   1. README_DEPLOYMENT.md - Panduan lengkap"
echo "   2. DEPLOY_CEPAT.md - Panduan ringkas 15 minit"
echo "   3. vercel.json - Config untuk Vercel"
echo "   4. render.yaml - Config untuk Render"
echo ""
echo "📱 LANGKAH SETERUSNYA:"
echo "   1. Baca README_DEPLOYMENT.md untuk panduan penuh"
echo "   2. Atau ikut DEPLOY_CEPAT.md untuk setup cepat"
echo "   3. Buat akaun di Vercel, Render & MongoDB (percuma)"
echo "   4. Push code ke GitHub"
echo "   5. Deploy!"
echo ""
echo "💡 TIPS:"
echo "   - Semua platform 100% percuma untuk project ini"
echo "   - Deployment ambil ~15-20 minit sahaja"
echo "   - Selepas deploy, boleh access dari mana-mana telefon!"
echo ""
echo "🆘 PERLUKAN BANTUAN?"
echo "   Baca troubleshooting section dalam README_DEPLOYMENT.md"
echo ""
echo "=================================================="
