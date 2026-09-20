# 🔬 AI Research Agent

A powerful single-agent AI research tool that generates comprehensive reports on any topic. Built with Streamlit, Groq LLM, and DuckDuckGo search.

## Features ✨

- **🤖 AI-Powered Research**: Uses Groq's fast LLM for intelligent analysis
- **🔍 Web Search Integration**: DuckDuckGo search for current information
- **📊 Multiple Report Styles**: Comprehensive, Brief, and Academic formats
- **⚙️ Customizable Settings**: Adjust temperature, token limit, and search results
- **📥 Export Reports**: Download reports as text files
- **🚀 Production Ready**: Streamlit deployment-ready code

## Prerequisites

- Python 3.8+
- Git
- Groq API Key (free from https://console.groq.com)

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-research-agent.git
cd ai-research-agent
```

### 2. Create Virtual Environment
```bash
# On Linux/Mac
python -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
```bash
# Copy example file
cp .env.example .env

# Edit .env and add your Groq API key
nano .env
```

Get your Groq API key:
1. Visit https://console.groq.com/keys
2. Create a new API key
3. Add it to your `.env` file

## Project Structure

```
ai-research-agent/
├── app.py                 # Main Streamlit application
├── research_agent.py      # Research agent logic
├── search_utils.py        # DuckDuckGo search integration
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── .streamlit/           # Streamlit config (created on first run)
└── screenshots/          # Screenshots for documentation
```

## Usage

### Local Development

1. **Start the application:**
```bash
streamlit run app.py
```

2. **Open in browser:**
The app will open at `http://localhost:8501`

3. **Use the app:**
   - Enter a research topic
   - Configure settings (temperature, tokens, search results)
   - Click "Generate Research Report"
   - View the generated report
   - Download as text file if needed

### Command Line Usage

For advanced usage, you can import and use the agent programmatically:

```python
from research_agent import ResearchAgent
from config import GROQ_API_KEY, MODEL_NAME

# Initialize agent
agent = ResearchAgent(
    groq_api_key=GROQ_API_KEY,
    model_name=MODEL_NAME,
    temperature=0.7,
    max_tokens=2000
)

# Search for information
results = agent.search("Machine Learning Trends 2024", num_results=5)

# Generate report
report = agent.generate_report("Machine Learning Trends 2024", results)
print(report)
```

## Configuration

### Environment Variables

Edit `.env` to customize:

```env
# Required
GROQ_API_KEY=your_api_key

# Optional
MODEL_NAME=mixtral-8x7b-32768
DEBUG=False
```

### Available Groq Models

- **mixtral-8x7b-32768**: Best for complex reasoning (default)
- **llama2-70b-4096**: Good general purpose
- **gemma-7b-it**: Lightweight, faster

## Deployment on Streamlit Cloud

### 1. Prepare for Deployment

Ensure these files are in your repo:
- `app.py`
- `research_agent.py`
- `search_utils.py`
- `config.py`
- `requirements.txt`
- `.streamlit/secrets.toml` (for production secrets)

### 2. Push to GitHub

```bash
# Initialize git repo (if not already done)
git init
git add .
git commit -m "Initial commit: AI Research Agent"

# Add remote
git remote add origin https://github.com/yourusername/ai-research-agent.git

# Push to GitHub
git push -u origin main
```

### 3. Deploy on Streamlit Cloud

1. Go to [Streamlit Cloud](https://streamlit.io/cloud)
2. Click "New app"
3. Connect your GitHub repository
4. Select the branch and `app.py` as main file
5. Click "Deploy"

### 4. Add Secrets

After deployment:
1. Click on the three dots (⋯) in the top right
2. Select "Settings"
3. Go to "Secrets" section
4. Add your secrets in the following format:

```
GROQ_API_KEY = "your_groq_api_key_here"
MODEL_NAME = "mixtral-8x7b-32768"
```

### 5. Monitor and Update

- View logs: Click "Manage app" → "View logs"
- Redeploy: Changes to main branch auto-deploy
- Manage secrets: Settings → Secrets

## Advanced Features

### Generate Quick Summary

```python
summary = agent.generate_quick_summary("AI in Healthcare")
print(summary)
```

### Follow-up Research

```python
follow_up = agent.add_follow_up_research(
    initial_topic="AI in Healthcare",
    follow_up_question="What are the regulatory challenges?",
    initial_report=initial_report
)
```

### News Search

```python
from search_utils import DuckDuckGoSearch

search = DuckDuckGoSearch()
news = search.search_news("AI Breakthrough", num_results=5)
```

### Batch Search

```python
queries = ["AI Ethics", "Machine Learning", "Deep Learning"]
results = search.batch_search(queries, num_results=3)
```

## Troubleshooting

### Issue: "GROQ_API_KEY not found"
**Solution**: 
- Ensure `.env` file exists in project root
- Check API key is correctly set
- Restart Streamlit app

### Issue: No search results found
**Solution**:
- Try a different/simpler search query
- Check internet connection
- Wait a moment and retry

### Issue: Report generation is slow
**Solution**:
- Reduce max_tokens setting
- Use a faster model (gemma-7b-it)
- Reduce number of search results

### Issue: Deployment fails on Streamlit Cloud
**Solution**:
- Check all dependencies in `requirements.txt`
- Verify secrets are set correctly
- Check logs in Streamlit Cloud dashboard

## Performance Tips

1. **Optimize Token Usage**
   - Start with 1000-1500 tokens for briefer reports
   - Increase only if needed

2. **Reduce Search Results**
   - 3-5 results usually sufficient for quality reports
   - More results = slower generation

3. **Model Selection**
   - Use `gemma-7b-it` for quick summaries
   - Use `mixtral-8x7b-32768` for complex analysis

4. **Caching**
   - Streamlit caches results automatically
   - Use "Clear Results" button to refresh

## Contributing

Contributions welcome! Areas to improve:
- [ ] Add more search engines (Google, Bing APIs)
- [ ] Implement caching for faster retrieval
- [ ] Add source citation formatting
- [ ] Support for different report export formats (PDF, Markdown)
- [ ] Chat interface for follow-up questions
- [ ] Custom report templates
- [ ] Multi-language support

## Roadmap

- [ ] v1.1: PDF export support
- [ ] v1.2: Markdown export and formatting
- [ ] v1.3: Real-time streaming output
- [ ] v2.0: Multi-agent research system
- [ ] v2.1: Fact-checking integration

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Security Best Practices

1. **Never commit secrets**
   - Use `.env` file locally
   - Use Streamlit Cloud secrets for production
   - Add `.env` to `.gitignore`

2. **API Key Safety**
   - Regenerate keys periodically
   - Use separate keys for dev/prod
   - Monitor API usage on Groq console

3. **Rate Limiting**
   - Be mindful of Groq API rate limits
   - Implement delays for batch operations

## Support & Resources

- **Groq Documentation**: https://console.groq.com/docs
- **Streamlit Documentation**: https://docs.streamlit.io
- **DuckDuckGo Search**: https://pypi.org/project/duckduckgo-search/
- **GitHub Issues**: Create an issue for bugs/features

## FAQ

**Q: Is this free to use?**
A: Yes! DuckDuckGo search is free, and Groq offers free API tier with generous limits.

**Q: Can I use different LLMs?**
A: Currently configured for Groq, but you can modify `research_agent.py` to use other LLM APIs.

**Q: How many reports can I generate?**
A: Depends on your Groq free tier quota. Check https://console.groq.com/usage

**Q: Can I customize the report format?**
A: Yes! Modify the `_create_prompt()` method in `research_agent.py`

**Q: Is my data stored anywhere?**
A: No. Reports are generated locally and only stored if you download them.

## Acknowledgments

- Built with [Streamlit](https://streamlit.io)
- Powered by [Groq](https://groq.com)
- Search by [DuckDuckGo](https://duckduckgo.com)

## Author

Created by: [Your Name]
GitHub: [Your GitHub Profile]
Email: [Your Email]

---

**Made with ❤️ for researchers and developers**

Questions? Open an issue on GitHub!
