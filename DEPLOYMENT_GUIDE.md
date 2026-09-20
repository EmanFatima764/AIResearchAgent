# 🚀 Deployment Guide - GitHub & Streamlit Cloud

Complete step-by-step guide to deploy your AI Research Agent on GitHub and Streamlit Cloud.

---

## Part 1: Prepare Your Project for GitHub

### Step 1: Ensure Project Structure

Your project folder should look like this:

```
ai-research-agent/
├── app.py
├── research_agent.py
├── search_utils.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── QUICKSTART.md
├── streamlit_config.toml
├── examples.py
└── .streamlit/
    └── (created automatically)
```

### Step 2: Create .streamlit/config.toml

Create `.streamlit/` folder and add this config:

```bash
mkdir .streamlit
```

Add the `streamlit_config.toml` file to `.streamlit/config.toml`

### Step 3: Final Security Check

Ensure you have `.env` in `.gitignore`:

```bash
# Verify .env is in .gitignore
grep -i "\.env" .gitignore
```

**Never commit your `.env` file!**

---

## Part 2: Push to GitHub

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Enter repository name: `ai-research-agent`
3. Add description: "AI-powered research report generator using Streamlit, Groq LLM, and DuckDuckGo search"
4. Choose "Public" (for free deployment on Streamlit Cloud)
5. Do NOT initialize with README (we already have one)
6. Click "Create repository"

### Step 2: Initialize Git (if not already done)

```bash
# Navigate to your project folder
cd ai-research-agent

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: AI Research Agent with Streamlit, Groq, and DuckDuckGo"

# Show the remote URL
git remote add origin https://github.com/YOUR_USERNAME/ai-research-agent.git

# Verify remote
git remote -v
```

### Step 3: Push to GitHub

```bash
# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 4: Verify on GitHub

1. Go to https://github.com/YOUR_USERNAME/ai-research-agent
2. Verify all files are there
3. Check that `.env` is NOT included
4. See the README at the bottom

**✅ Your code is now on GitHub!**

---

## Part 3: Deploy on Streamlit Cloud

### Step 1: Sign Up for Streamlit Cloud

1. Go to https://streamlit.io/cloud
2. Click "Sign up"
3. Choose "Sign up with GitHub"
4. Authorize Streamlit to access your GitHub

### Step 2: Deploy Your App

1. Click "New app" on Streamlit Cloud dashboard
2. Select your repository: `YOUR_USERNAME/ai-research-agent`
3. Select branch: `main`
4. Set main file path: `app.py`
5. Click "Deploy"

**⏳ Streamlit will now build and deploy your app (2-3 minutes)**

### Step 3: Add Secrets

Once deployed:

1. Click the **⋮** (three dots) in top right
2. Select **"Settings"**
3. Go to **"Secrets"** tab
4. Add your secrets in this format:

```
GROQ_API_KEY = "your_groq_api_key_here"
MODEL_NAME = "mixtral-8x7b-32768"
DEBUG = "False"
```

5. Click "Save"
6. App will automatically redeploy

**✅ Your app is now live!**

### Step 4: Share Your App

Your app is now public at:
```
https://your-username-ai-research-agent.streamlit.app
```

Share this link with others!

---

## Part 4: Maintain Your Deployment

### Making Updates

Any push to `main` branch auto-deploys:

```bash
# Make changes to your code
nano app.py

# Commit changes
git add .
git commit -m "Update: improved report formatting"

# Push to GitHub (auto-deploys to Streamlit)
git push origin main
```

**The app updates within 1-2 minutes!**

### Monitor Your App

1. Go to Streamlit Cloud dashboard
2. Click on your app
3. Click "Manage app" → "View logs" to see:
   - Build status
   - Errors
   - Recent activity

### Check Resource Usage

1. Dashboard → Your app → "Manage app"
2. View CPU and memory usage
3. Streamlit Cloud free tier includes:
   - 1 GB RAM per app
   - ~30-40 minutes compute time per day

### Update Secrets

To update your API key:

1. Go to app settings
2. Click "Secrets"
3. Update the value
4. Click "Save" (app redeployes automatically)

---

## Part 5: Troubleshooting Deployment

### Issue: "App failed to deploy"

**Solution:**
1. Check "View logs" in Streamlit Cloud
2. Common causes:
   - Missing package in `requirements.txt`
   - Python syntax error
   - Secret not set

**Fix:**
```bash
# Add missing package
pip install [package_name]
pip freeze | grep [package_name] >> requirements.txt

# Push update
git add requirements.txt
git commit -m "Add missing dependency"
git push origin main
```

### Issue: "GROQ_API_KEY not found"

**Solution:**
1. Go to app → Settings → Secrets
2. Verify the secret is set correctly:
   ```
   GROQ_API_KEY = "sk-..."  # Must have quotes!
   ```
3. Check exact key name in code: `os.getenv("GROQ_API_KEY")`

### Issue: "Module not found" error

**Solution:**
1. Ensure all imports are in `requirements.txt`:
   ```
   streamlit==1.31.0
   groq==0.4.2
   duckduckgo-search==3.9.10
   python-dotenv==1.0.0
   requests==2.31.0
   ```
2. Update requirements
3. Push changes

### Issue: App is slow

**Solution:**
1. Streamlit Cloud free tier has resource limits
2. Optimize:
   - Cache results: `@st.cache_data`
   - Reduce search results: 3-5 instead of 10
   - Use faster model: `gemma-7b-it`
   - Reduce max tokens: 1000-1500

### Issue: "Port already in use" (local testing)

**Solution:**
```bash
streamlit run app.py --server.port 8502
```

---

## Part 6: Best Practices

### GitHub Best Practices

1. **Meaningful Commits**
   ```bash
   # Good
   git commit -m "Add support for academic report style"
   
   # Bad
   git commit -m "update"
   ```

2. **Keep Secrets Secret**
   - Never push `.env`
   - Use `.env.example` for reference
   - Use GitHub Secrets for CI/CD

3. **Regular Updates**
   ```bash
   # Keep dependencies fresh
   pip install --upgrade -r requirements.txt
   
   # Test before pushing
   streamlit run app.py
   ```

### Deployment Best Practices

1. **Version Your Dependencies**
   ```
   streamlit==1.31.0  # Specific version, not ~= or >=
   groq==0.4.2
   ```

2. **Test Locally First**
   ```bash
   # Test with production config
   streamlit run app.py
   ```

3. **Monitor After Deploy**
   - Check logs for errors
   - Test the app manually
   - Watch performance metrics

### Security Best Practices

1. **Rotate API Keys Periodically**
   - Old key: Save as backup
   - New key: Update in Streamlit Secrets
   - Delete old key from Groq console

2. **Use Environment Variables**
   - Never hardcode secrets
   - Use `os.getenv()` for access
   - Validate in `config.py`

3. **Monitor API Usage**
   - Check Groq console for usage
   - Set up rate limiting if needed
   - Alert if usage spikes

---

## Part 7: Advanced Deployment

### Custom Domain (Optional)

For a custom domain with Streamlit Cloud Pro:

1. Upgrade to Streamlit Cloud Pro
2. Go to app settings
3. Add custom domain
4. Update DNS records

### CI/CD Pipeline (Optional)

Automate testing before deployment:

1. Create `.github/workflows/test.yml`
2. Run tests on every push
3. Only deploy if tests pass

Example workflow:
```yaml
name: Test

on: [push]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest
      - name: Run tests
        run: pytest
```

### Performance Optimization

For faster deployment:

1. Use `.dockerignore` to exclude large files
2. Minimize `requirements.txt`
3. Use lightweight models (gemma-7b-it)
4. Cache results aggressively

---

## Part 8: Useful Commands

### Git Commands

```bash
# Check status
git status

# View recent commits
git log --oneline -5

# Undo last commit (before push)
git reset --soft HEAD~1

# Stash changes
git stash

# Switch branch
git checkout -b new-feature
```

### Streamlit Commands

```bash
# Run app
streamlit run app.py

# Clear cache
streamlit cache clear

# Check version
streamlit --version

# Config info
streamlit config show
```

### Package Management

```bash
# Install from requirements
pip install -r requirements.txt

# Update all packages
pip install --upgrade -r requirements.txt

# Generate requirements from current env
pip freeze > requirements.txt

# Check for outdated packages
pip list --outdated
```

---

## Part 9: Post-Deployment Checklist

- [ ] App is live on GitHub
- [ ] App is deployed on Streamlit Cloud
- [ ] Secrets are set correctly
- [ ] App loads without errors
- [ ] Can enter research topic
- [ ] Can generate report
- [ ] Can download report
- [ ] No sensitive data in repo
- [ ] README is visible on GitHub
- [ ] QUICKSTART.md is accessible
- [ ] Link is shared and working

---

## Part 10: Getting Help

### Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **Groq Docs**: https://console.groq.com/docs
- **Git Docs**: https://git-scm.com/doc
- **GitHub Help**: https://docs.github.com

### Common Questions

**Q: How do I update my app after deployment?**
A: Push to main branch, automatic deployment happens within 1-2 minutes.

**Q: Can I use a private repository?**
A: Only with Streamlit Cloud Pro. Free tier requires public repos.

**Q: How often can I update?**
A: Unlimited! Update as often as you want.

**Q: Can I have multiple deployed versions?**
A: Yes! Deploy from different branches:
   - `main` → production
   - `dev` → staging
   - `feature/*` → experimental

**Q: How do I revert a deployment?**
A: Push a revert commit to GitHub:
   ```bash
   git revert HEAD
   git push origin main
   ```

---

## Summary

```
Local Development
       ↓ (git push)
     GitHub
       ↓ (auto-deploy)
  Streamlit Cloud
       ↓
   Public URL
       ↓
   Share with World! 🌍
```

**Congratulations! Your AI Research Agent is live! 🎉**

---

Made with ❤️ for developers and researchers
