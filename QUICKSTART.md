# 🚀 Quick Start Guide - AI Research Agent

Get your AI Research Agent up and running in 5 minutes!

## Step 1: Get Groq API Key (2 minutes)

1. Go to https://console.groq.com
2. Sign up or log in
3. Click on "API Keys" in the left sidebar
4. Click "Create New API Key"
5. Copy your API key (keep it safe!)

## Step 2: Clone & Setup (2 minutes)

### On Mac/Linux:
```bash
# Clone the repository
git clone https://github.com/yourusername/ai-research-agent.git
cd ai-research-agent

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
```

### On Windows:
```bash
# Clone the repository
git clone https://github.com/yourusername/ai-research-agent.git
cd ai-research-agent

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
```

## Step 3: Configure API Key (1 minute)

Edit the `.env` file:

**Mac/Linux:**
```bash
nano .env
```

**Windows:**
```bash
notepad .env
```

Add your Groq API key:
```
GROQ_API_KEY=your_actual_api_key_here
```

Save and close.

## Step 4: Run the App (immediately!)

```bash
streamlit run app.py
```

The app will automatically open at `http://localhost:8501`

## Step 5: Use It!

1. **Enter a research topic** (e.g., "Impact of AI on Education")
2. **Configure settings** (optional - use defaults for best results)
3. **Click "Generate Research Report"**
4. **Download the report** or copy the text

That's it! 🎉

---

## Common Issues & Quick Fixes

### "ModuleNotFoundError: No module named 'streamlit'"
**Fix:** Make sure virtual environment is activated
```bash
# Mac/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### "GROQ_API_KEY not found"
**Fix:** Check .env file exists and has your key
```bash
# Verify file exists
ls .env  # Mac/Linux
dir .env  # Windows

# Check content
cat .env  # Mac/Linux
type .env  # Windows
```

### "Connection error" or "No internet"
**Fix:** Check your internet connection and try again

### Port 8501 already in use
**Fix:** Use a different port
```bash
streamlit run app.py --server.port 8502
```

---

## Next Steps

### Try Advanced Features:
- Change report style (Brief, Academic, Comprehensive)
- Adjust temperature and max tokens
- Download reports as text files

### Run Code Examples:
```bash
python examples.py
```

### Deploy to Streamlit Cloud (Free):

1. Push code to GitHub
2. Go to https://streamlit.io/cloud
3. Click "New app" and connect your repo
4. Add GROQ_API_KEY in Settings → Secrets

---

## Keyboard Shortcuts (in Streamlit)

- `c`: Clear cache
- `r`: Rerun app
- `s`: Save state to URL

---

## Performance Tips

1. **Use default settings** - They're optimized
2. **Search fewer results** - 3-5 is usually enough
3. **Reduce max tokens** - 1000-1500 for faster generation
4. **Use gemma model** - Faster for quick summaries

```python
# In app.py, change temperature and max_tokens sliders:
temperature = 0.5  # Less creative but faster
max_tokens = 1000  # Shorter reports
```

---

## Environment Variables Explained

```env
# Required - Get from https://console.groq.com/keys
GROQ_API_KEY=your_key

# Optional - Which AI model to use
MODEL_NAME=mixtral-8x7b-32768
# Other options: llama2-70b-4096, gemma-7b-it

# Optional - Development mode
DEBUG=False
```

---

## Getting Help

If something doesn't work:

1. **Check the README.md** for detailed docs
2. **Check examples.py** for code samples
3. **Create an issue** on GitHub with:
   - What you did
   - What happened
   - Error message (if any)
   - Your Python version (`python --version`)

---

## What's Next?

- ✅ Try researching different topics
- ✅ Experiment with different report styles
- ✅ Download and share reports
- ✅ Deploy your own version to Streamlit Cloud
- ✅ Customize the app (colors, settings, etc.)

---

## Pro Tips

💡 **Tip 1:** Be specific in your search topic
- ❌ "AI" → Too broad
- ✅ "AI applications in healthcare 2024" → Better

💡 **Tip 2:** Use existing reports as follow-up source
- Generate initial report
- Ask follow-up questions using the report

💡 **Tip 3:** Combine with other tools
- Export report to Word
- Use in presentations
- Share via email

---

**Enjoy your AI Research Agent! 🔬**

Made with ❤️ using Streamlit, Groq, and DuckDuckGo
