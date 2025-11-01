# Steps to Push Code to GitHub

## Prerequisites
1. You have a GitHub account
2. You've created the repository: https://github.com/notreallymani/firstname-lastname-mood2emoji
3. You have Git installed on your computer

## Step-by-Step Instructions

### Step 1: Initialize Git Repository
```bash
git init
```

### Step 2: Add Remote Repository
```bash
git remote add origin https://github.com/notreallymani/firstname-lastname-mood2emoji.git
```

### Step 3: Add All Files
```bash
git add .
```

### Step 4: Create Initial Commit
```bash
git commit -m "Initial commit: Mood2Emoji app with TextBlob sentiment analysis"
```

### Step 5: Set Branch to Main (if needed)
```bash
git branch -M main
```

### Step 6: Push to GitHub
```bash
git push -u origin main
```

## If You Get Authentication Errors

If you see authentication errors, you may need to:

### Option A: Use Personal Access Token
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate a new token with `repo` permissions
3. Use the token as password when prompted

### Option B: Use SSH (if configured)
```bash
git remote set-url origin git@github.com:notreallymani/firstname-lastname-mood2emoji.git
git push -u origin main
```

## Verify Upload

After pushing, visit: https://github.com/notreallymani/firstname-lastname-mood2emoji
You should see all your files including:
- app.py
- requirements.txt
- README.md
- lesson_plan.pdf
- lesson_plan.md
- generate_pdf.py (optional)
- INSTALL_TEXTBLOB.md (optional)

## Files to Include
✅ Include:
- app.py
- requirements.txt
- README.md
- lesson_plan.pdf
- lesson_plan.md
- .gitignore

❌ Exclude (already in .gitignore):
- venv/ folder
- __pycache__/
- *.pyc files

