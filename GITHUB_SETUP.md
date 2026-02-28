# How to Push to GitHub

Follow these steps to create and push this project to a public GitHub repository:

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Fill in the details:
   - **Repository name:** `country-forecast-ml` (or your preferred name)
   - **Description:** ML project for country economic forecasting with REST API, tests, and Docker
   - **Visibility:** ✅ Public
   - **Initialize:** ❌ Do NOT initialize with README (we already have one)
3. Click "Create repository"

## Step 2: Initialize Local Git Repository

Open a terminal in the project directory and run:

```bash
cd C:\VetsEZ\Org\country-forecast-ml

# Initialize git repository
git init

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: Complete ML project with API, tests, Docker, and documentation"
```

## Step 3: Connect to GitHub

Replace `YOUR_USERNAME` with your GitHub username:

```bash
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/country-forecast-ml.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 4: Verify

1. Go to your repository on GitHub
2. Verify all files are uploaded
3. Check that README.md displays correctly

## Alternative: Using GitHub Desktop

1. Open GitHub Desktop
2. Click "Add" → "Add Existing Repository"
3. Browse to `C:\VetsEZ\Org\country-forecast-ml`
4. Click "Publish repository"
5. Check "Public" and publish

## What Gets Pushed

Your repository will include:
- ✅ Source code (`src/`)
- ✅ Unit tests (`tests/`)
- ✅ Scripts (`scripts/`)
- ✅ Docker configuration
- ✅ Documentation (`docs/`)
- ✅ Jupyter notebook (`notebooks/`)
- ✅ README and setup guides
- ✅ CI/CD workflow (`.github/workflows/`)

## What's Excluded (via .gitignore)

- ❌ `__pycache__/` - Python cache
- ❌ `*.pyc` - Compiled Python
- ❌ `.pytest_cache/` - Test cache
- ❌ `data/raw/*.csv` - Raw data files
- ❌ `models/*.pkl` - Trained models
- ❌ `logs/*.log` - Log files
- ❌ `venv/` - Virtual environment

## After Pushing

### Enable GitHub Actions (CI/CD)
1. Go to your repo → "Actions" tab
2. Click "I understand my workflows, go ahead and enable them"
3. The CI/CD pipeline will run automatically on push

### Add Repository Badges (Optional)

Add these to the top of README.md:

```markdown
![Tests](https://github.com/YOUR_USERNAME/country-forecast-ml/workflows/CI%2FCD%20Pipeline/badge.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
```

## Sharing Your Repository

Your repository URL will be:
```
https://github.com/YOUR_USERNAME/country-forecast-ml
```

Share this link for peer review!

## Updating After Changes

```bash
# Make changes to files
git add .
git commit -m "Description of changes"
git push
```

## Need Help?

- GitHub Docs: https://docs.github.com/
- Git Basics: https://git-scm.com/book/en/v2/Getting-Started-Git-Basics

---

**Note:** Make sure you have Git installed. Check with:
```bash
git --version
```

If not installed, download from: https://git-scm.com/downloads
