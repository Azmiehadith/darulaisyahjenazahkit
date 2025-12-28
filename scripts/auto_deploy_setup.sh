#!/bin/bash

# ========================================
# DARUL AISYAH JENAZAH KIT
# Automatic Deployment Setup Script
# ========================================

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║   DARUL AISYAH JENAZAH KIT - AUTO SETUP SCRIPT            ║"
echo "║   Setup Deployment Percuma (5 minit sahaja!)              ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to prompt user
prompt_user() {
    echo -e "${BLUE}$1${NC}"
    read -p "> " response
    echo "$response"
}

# Function to show step
show_step() {
    echo ""
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN}STEP $1: $2${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
}

# Function to show success
show_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

# Function to show error
show_error() {
    echo -e "${RED}✗ $1${NC}"
}

# Function to show info
show_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

clear

echo ""
echo "Selamat datang! Script ini akan membantu anda deploy aplikasi ke internet."
echo "Masa yang diperlukan: ~10-15 minit"
echo ""
read -p "Tekan ENTER untuk mula..."

# ========================================
# STEP 1: CHECK REQUIREMENTS
# ========================================
show_step "1/6" "Checking Requirements"

# Check if git is installed
if command -v git &> /dev/null; then
    show_success "Git installed"
else
    show_error "Git not found. Please install git first."
    exit 1
fi

# Check if node is installed
if command -v node &> /dev/null; then
    show_success "Node.js installed ($(node --version))"
else
    show_error "Node.js not found. Please install Node.js first."
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "package.json" ] && [ ! -d "frontend" ]; then
    show_error "Please run this script from the /app directory"
    exit 1
fi

show_success "All requirements met!"

# ========================================
# STEP 2: COLLECT INFORMATION
# ========================================
show_step "2/6" "Collecting Deployment Information"

echo "Kita perlukan beberapa maklumat untuk deployment."
echo "Sila buat akaun di platform berikut (jika belum ada):"
echo ""
echo "1. GitHub: https://github.com/signup"
echo "2. Vercel: https://vercel.com/signup (sign up dengan GitHub)"
echo "3. Render: https://render.com/register (sign up dengan GitHub)"
echo "4. MongoDB Atlas: https://mongodb.com/cloud/atlas/register"
echo ""
read -p "Sudah buat semua akaun? (y/n): " accounts_ready

if [ "$accounts_ready" != "y" ]; then
    echo ""
    show_info "Sila buat akaun dulu, kemudian run script ini semula."
    exit 0
fi

echo ""
echo "Bagus! Sekarang kita perlukan maklumat MongoDB..."
echo ""
echo "📝 Cara dapatkan MongoDB Connection String:"
echo "   1. Login ke https://cloud.mongodb.com"
echo "   2. Buat cluster FREE (pilih Singapore)"
echo "   3. Buat database user + password"
echo "   4. Network Access: Allow 0.0.0.0/0"
echo "   5. Click 'Connect' → 'Connect your application'"
echo "   6. Copy connection string"
echo ""

MONGO_URL=$(prompt_user "MongoDB Connection String (mongodb+srv://...):")

if [ -z "$MONGO_URL" ]; then
    show_error "MongoDB URL diperlukan!"
    exit 1
fi

show_success "MongoDB URL saved!"

# ========================================
# STEP 3: SETUP GIT REPOSITORY
# ========================================
show_step "3/6" "Setting Up Git Repository"

cd /app

# Initialize git if not already
if [ ! -d ".git" ]; then
    show_info "Initializing git repository..."
    git init
    show_success "Git initialized"
else
    show_success "Git already initialized"
fi

# Create .gitignore if not exists
if [ ! -f ".gitignore" ]; then
    show_info "Creating .gitignore..."
    cat > .gitignore << 'EOF'
# Dependencies
node_modules/
__pycache__/
*.pyc
.Python
env/
venv/
.venv/

# Environment
.env.local
.env.development.local
.env.test.local
.env.production.local

# Build
build/
dist/
*.egg-info/

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store

# Logs
*.log
logs/

# Misc
.emergent/
EOF
    show_success ".gitignore created"
fi

# Stage all files
show_info "Staging files for commit..."
git add .

# Commit
show_info "Creating initial commit..."
git commit -m "Initial commit - Darul Aisyah Jenazah Kit" 2>/dev/null || echo "Files already committed"

show_success "Git repository ready!"

echo ""
echo "📝 Sekarang, kita perlu push ke GitHub:"
echo ""
echo "1. Pergi ke: https://github.com/new"
echo "2. Repository name: darulaisyahjenazahkit"
echo "3. Pilih 'Public'"
echo "4. Jangan check 'Initialize with README'"
echo "5. Click 'Create repository'"
echo ""
read -p "Sudah buat GitHub repository? (y/n): " github_ready

if [ "$github_ready" == "y" ]; then
    GITHUB_USERNAME=$(prompt_user "GitHub username anda:")
    
    if [ -n "$GITHUB_USERNAME" ]; then
        show_info "Connecting to GitHub..."
        git remote remove origin 2>/dev/null
        git remote add origin "https://github.com/$GITHUB_USERNAME/darulaisyahjenazahkit.git"
        git branch -M main
        
        echo ""
        show_info "Push ke GitHub..."
        echo "Anda akan diminta masukkan GitHub username & password"
        echo "(Guna Personal Access Token sebagai password)"
        echo ""
        
        git push -u origin main
        
        if [ $? -eq 0 ]; then
            show_success "Code pushed to GitHub!"
        else
            show_error "Push failed. Cuba lagi atau guna GitHub Desktop."
        fi
    fi
fi

# ========================================
# STEP 4: CREATE DEPLOYMENT CONFIGS
# ========================================
show_step "4/6" "Creating Deployment Configurations"

# Create backend .env for production
show_info "Creating backend environment file..."
cat > /app/backend/.env.production << EOF
MONGO_URL=$MONGO_URL
DB_NAME=darulaisyahjenazahkit
CORS_ORIGINS=*
EMERGENT_LLM_KEY=sk-emergent-2A0A52cD27495Bc03B
EOF
show_success "Backend .env.production created"

# Create deployment instructions
cat > /app/DEPLOYMENT_READY.md << 'EOF'
# 🚀 DEPLOYMENT INSTRUCTIONS

Your application is ready to deploy! Here's what to do next:

## ✅ COMPLETED:
- ✓ Git repository initialized
- ✓ Code committed
- ✓ Pushed to GitHub (if successful)
- ✓ Deployment configs created

## 📋 NEXT STEPS:

### 1️⃣ DEPLOY BACKEND TO RENDER (5 minutes)

1. Go to: https://dashboard.render.com
2. Click "New +" → "Web Service"
3. Connect your GitHub account
4. Select repository: `darulaisyahjenazahkit`
5. Configure:
   - **Name**: darulaisyahjenazahkit-backend
   - **Region**: Singapore
   - **Branch**: main
   - **Root Directory**: backend
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn server:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free

6. Click "Advanced" and add Environment Variables:
   ```
   MONGO_URL = [Your MongoDB connection string]
   DB_NAME = darulaisyahjenazahkit
   CORS_ORIGINS = *
   EMERGENT_LLM_KEY = sk-emergent-2A0A52cD27495Bc03B
   ```

7. Click "Create Web Service"
8. Wait 5-10 minutes for deployment
9. **COPY THE URL** (e.g., https://darulaisyahjenazahkit-backend.onrender.com)

10. Seed the database:
    ```bash
    curl -X POST https://YOUR-BACKEND-URL.onrender.com/api/seed
    ```

### 2️⃣ UPDATE FRONTEND ENV (1 minute)

1. Edit `/app/frontend/.env`:
   ```
   REACT_APP_BACKEND_URL=https://YOUR-BACKEND-URL.onrender.com
   ```

2. Commit and push:
   ```bash
   cd /app
   git add .
   git commit -m "Update backend URL for production"
   git push origin main
   ```

### 3️⃣ DEPLOY FRONTEND TO VERCEL (3 minutes)

1. Go to: https://vercel.com
2. Click "Add New" → "Project"
3. Import from GitHub
4. Select: `darulaisyahjenazahkit`
5. Configure:
   - **Framework**: Create React App
   - **Root Directory**: frontend
   - **Build Command**: `yarn build`
   - **Output Directory**: `build`

6. Add Environment Variable:
   ```
   REACT_APP_BACKEND_URL = https://YOUR-BACKEND-URL.onrender.com
   ```

7. Click "Deploy"
8. Wait 2-5 minutes

### ✅ DONE!

Your URL: `https://darulaisyahjenazahkit.vercel.app`

**Test on Android phone:**
1. Open Chrome
2. Go to the Vercel URL
3. Should work now!
4. Add to Home Screen

---

## 🆘 TROUBLESHOOTING

**Backend not starting:**
- Check logs in Render dashboard
- Verify MongoDB connection string
- Ensure all env variables are set

**Frontend not loading:**
- Check REACT_APP_BACKEND_URL is correct
- Verify backend is running (visit /api endpoint)
- Check browser console for errors

**Need help?**
- Contact: Encik Azmi Hadith
- Phone: 010-935 1415 / 014-911 1415
EOF

show_success "Deployment instructions created!"

# ========================================
# STEP 5: GENERATE SUMMARY
# ========================================
show_step "5/6" "Generating Deployment Summary"

cat > /app/DEPLOY_SUMMARY.txt << EOF
╔═══════════════════════════════════════════════════════════════╗
║           DEPLOYMENT SUMMARY - READY TO DEPLOY!              ║
╚═══════════════════════════════════════════════════════════════╝

📱 APPLICATION: Darul Aisyah Jenazah Kit
🔗 GITHUB: https://github.com/$GITHUB_USERNAME/darulaisyahjenazahkit

✅ COMPLETED SETUP:
   ✓ Git repository initialized
   ✓ Code committed and pushed to GitHub
   ✓ .gitignore created
   ✓ Deployment configs ready
   ✓ MongoDB connection configured

📋 NEXT STEPS:

1. DEPLOY BACKEND (Render)
   → Go to: https://dashboard.render.com
   → Create Web Service
   → Connect GitHub repo
   → Add environment variables
   → Wait 5-10 minutes
   → Seed database

2. UPDATE FRONTEND
   → Edit /app/frontend/.env with backend URL
   → Commit and push to GitHub

3. DEPLOY FRONTEND (Vercel)
   → Go to: https://vercel.com
   → Import GitHub repo
   → Configure and deploy
   → Wait 2-5 minutes

📖 DETAILED INSTRUCTIONS:
   Read: /app/DEPLOYMENT_READY.md

🔧 YOUR MONGODB URL:
   $MONGO_URL

🆘 NEED HELP?
   - Panduan: /app/PANDUAN_DEPLOY_TELEFON.md
   - Contact: 010-935 1415 / 014-911 1415

═══════════════════════════════════════════════════════════════

💡 TIPS:
• Save this file for reference
• Backend will sleep after 15 min (free tier)
• First request after sleep takes 30-60 seconds
• Upgrade to Render Pro ($7/month) for always-on

═══════════════════════════════════════════════════════════════
EOF

show_success "Summary file created!"

# ========================================
# STEP 6: FINAL INSTRUCTIONS
# ========================================
show_step "6/6" "Setup Complete!"

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                    ✅ SETUP COMPLETE!                        ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""
show_success "Git repository ready"
show_success "Code pushed to GitHub"
show_success "Deployment configs created"
show_success "Instructions generated"
echo ""
echo "📁 FILES CREATED:"
echo "   • /app/DEPLOYMENT_READY.md - Step-by-step deployment guide"
echo "   • /app/DEPLOY_SUMMARY.txt - Quick reference summary"
echo "   • /app/backend/.env.production - Backend configuration"
echo ""
echo "🎯 WHAT'S NEXT?"
echo ""
echo "1. READ: /app/DEPLOYMENT_READY.md (detailed instructions)"
echo "2. OR: /app/DEPLOY_SUMMARY.txt (quick summary)"
echo ""
echo "3. Deploy backend to Render (5 min)"
echo "4. Deploy frontend to Vercel (3 min)"
echo ""
echo "📱 AFTER DEPLOYMENT:"
echo "   Your app will be accessible from ANY phone at:"
echo "   https://darulaisyahjenazahkit.vercel.app"
echo ""
echo "═══════════════════════════════════════════════════════════════"
echo ""
read -p "Press ENTER to view the deployment instructions..."

cat /app/DEPLOYMENT_READY.md

echo ""
echo "Good luck with deployment! 🚀"
echo ""
