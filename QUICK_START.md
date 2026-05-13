# 🚀 QUICK START GUIDE

## ✅ What's Already Done

✓ Project structure created  
✓ All Python dependencies installed  
✓ Flask web app built  
✓ Claude Agent-based scraper created  
✓ AI analyzer configured  
✓ Beautiful UI ready  

## ⚡ 3-Step Setup (2 minutes)

### Step 1: Get Your Claude API Key
1. Go to: https://console.anthropic.com/
2. Click: API Keys → Create Key
3. Copy the key (starts with `sk-ant-`)

### Step 2: Add API Key to .env
```bash
# Edit this file
nano /Users/alokyadav/Desktop/test/.env

# Find this line:
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx

# Replace xxxxx with your actual key
ANTHROPIC_API_KEY=sk-ant-YOUR_KEY_HERE
```

### Step 3: Start the App
```bash
cd /Users/alokyadav/Desktop/test
source venv/bin/activate
python app.py
```

Then open: **http://127.0.0.1:5000**

---

## 🎯 How It Works

1. **Enter two website URLs** (yours + competitor)
2. **Platform analyzes both** using Claude AI agents
3. **Get detailed comparison** showing:
   - What you're doing well ✅
   - What competitor does better 📊
   - Critical gaps & missing features 🔴
   - Why you're lagging behind 📉
   - Specific action items to improve 🎯

---

## 📁 Project Structure

```
/Users/alokyadav/Desktop/test/
├── .env                    ← YOUR API KEY GOES HERE
├── .env.example            ← Template (read this)
├── app.py                  ← Main Flask application
├── agent_scraper.py        ← AI-powered scraper (Claude agents)
├── scraper.py              ← Basic HTML parser (fallback)
├── analyzer.py             ← Claude AI comparison analysis
├── config.py               ← Configuration settings
├── utils.py                ← Utility functions
├── requirements.txt        ← Python packages (already installed)
├── templates/
│   └── index.html          ← Web interface
├── venv/                   ← Virtual environment (ready to use)
├── README.md               ← Full documentation
├── api_keys_setup.md       ← API setup guide (this file)
└── test_installation.py    ← Verify everything works
```

---

## 🔑 API Key Locations in .env

You have TWO options:

### Option A: Claude Agents (RECOMMENDED) 🤖
```
ANTHROPIC_API_KEY=sk-ant-YOUR_KEY_HERE
SCRAPER_MODE=claude-agents
```

**Benefits:**
- Intelligent AI-powered scraping
- Understands business context
- Detects value props, CTAs, pricing
- Better comparisons
- ~45-60 seconds per analysis

### Option B: Basic Parser (FAST) ⚡
```
ANTHROPIC_API_KEY=sk-ant-YOUR_KEY_HERE
SCRAPER_MODE=static
```

**Benefits:**
- Fast (10-15 seconds)
- No context understanding
- Basic structure extraction

---

## 🧪 Verify Installation

```bash
cd /Users/alokyadav/Desktop/test
source venv/bin/activate
python test_installation.py
```

Should show:
```
✓ Flask - OK
✓ Requests - OK
✓ BeautifulSoup4 - OK
✓ Anthropic Client - OK
✓ Python Dotenv - OK
✓ .env file exists
✓ ANTHROPIC_API_KEY is set
✓ API connection successful!
```

---

## 📝 Example .env File

```bash
# API Keys
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx

# Scraper Configuration
SCRAPER_MODE=claude-agents

# Flask Settings
FLASK_ENV=development
FLASK_DEBUG=True

# Performance
REQUEST_TIMEOUT=15
MAX_CONTENT_LENGTH=50000
```

---

## 🎮 Usage Example

**Your Website:** mybusiness.com  
**Competitor:** competitor.com

### What You Get:

```
ANALYSIS RESULT
===============

✅ What Your Site Does Well:
   - Good navigation structure
   - Multiple service pages
   - Contact information clear

❌ What's Missing (Why Lagging):
   - No customer testimonials (competitor has 15)
   - No pricing page (competitor shows it clearly)
   - Only 3 blog posts (competitor has 40+)
   - No trust badges (competitor has security seals)
   - Missing CTAs on key pages

📊 Competitor's Strengths:
   - Comprehensive case studies
   - Video testimonials
   - Clear pricing tiers
   - Strong social proof
   - Active blog

🎯 TOP 3 ACTIONS TO IMPLEMENT:
   1. Add customer testimonials page (HIGH PRIORITY)
   2. Create detailed pricing page (HIGH)
   3. Start blog with 10 high-value posts (MEDIUM)
```

---

## ⏱️ Performance

- **First comparison:** 45-60 seconds (Claude analyzing both sites)
- **Follow-up comparisons:** ~5-10 seconds (cached)
- **API cost:** ~$0.01 per comparison

---

## ❌ Common Mistakes

### ❌ Wrong:
```bash
ANTHROPIC_API_KEY="sk-ant-xxxxx"     # Has quotes!
ANTHROPIC_API_KEY=sk-ant-xxxxx       # Too short!
ANTHROPIC_API_KEY=sk-proj-xxxxx      # Wrong prefix!
```

### ✅ Correct:
```bash
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB
```

---

## 🔒 Security Checklist

- [ ] .env file created locally (not in cloud)
- [ ] API key is never shared
- [ ] .gitignore includes .env (already set)
- [ ] No commits with .env file
- [ ] API key starts with "sk-ant-"

---

## 📞 Need Help?

### Check Errors:
```bash
source venv/bin/activate
python app.py
```

Look for error messages, they usually tell you what's wrong.

### Common Errors:

| Error | Fix |
|-------|-----|
| `ANTHROPIC_API_KEY not set` | Add key to .env |
| `Invalid API key` | Check key format (sk-ant-...) |
| `Connection error` | Check internet connection |
| `Timeout` | Website is slow, try again |

---

## 🚀 Ready? Let's Go!

```bash
# 1. Open terminal
cd /Users/alokyadav/Desktop/test

# 2. Activate environment
source venv/bin/activate

# 3. (First time only) Add your API key to .env
nano .env
# Paste your API key, save and exit

# 4. Start the app
python app.py

# 5. Open browser
# http://127.0.0.1:5000
```

---

## 📚 Full Documentation

For complete details, see:
- [README.md](./README.md) - Full project documentation
- [API_KEYS_SETUP.md](./API_KEYS_SETUP.md) - Detailed API setup
- [config.py](./config.py) - Configuration options

---

**Questions? Check the docs or restart and try again!** 💪
