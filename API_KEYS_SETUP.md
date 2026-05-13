# 🔑 API Keys & Configuration Guide

## Quick Setup

### 1. **Environment File Location**

```bash
/Users/alokyadav/Desktop/test/.env
```

This is where you paste ALL API keys.

---

## 📋 Getting Your Claude API Key

### Step-by-Step Instructions:

#### 1. Go to Anthropic Console
- Open: https://console.anthropic.com/
- Sign in or create an account

#### 2. Create API Key
1. Click **"API Keys"** in the left sidebar
2. Click **"Create Key"** button
3. Give it a name (e.g., "Website Comparison Platform")
4. Copy the key that starts with **`sk-ant-`**

#### 3. Add to .env File

**Edit this file:**
```
/Users/alokyadav/Desktop/test/.env
```

**Find this line:**
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx
```

**Replace it with your actual key:**
```
ANTHROPIC_API_KEY=sk-ant-PASTE_YOUR_KEY_HERE
```

### Example:
```
# BEFORE (Template)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx

# AFTER (Your actual key)
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB
```

---

## 🤖 Scraper Mode Configuration

### In the `.env` File:

```
# Choose scraper mode
SCRAPER_MODE=claude-agents
```

### Two Options:

#### Option 1: **Claude Agents (AI-Powered)** ⭐ **RECOMMENDED**
```
SCRAPER_MODE=claude-agents
```

**What it does:**
- Uses Claude AI to intelligently extract website information
- Understands business context, not just HTML parsing
- Identifies value propositions, CTAs, testimonials, pricing
- Better for business-level analysis
- Analyzes what truly matters from a business perspective

**Time:** ~45-60 seconds per comparison

---

#### Option 2: **Static Parser (BeautifulSoup)**
```
SCRAPER_MODE=static
```

**What it does:**
- Uses traditional HTML parsing
- Extracts structure, links, headings, content
- Faster but less intelligent
- No business context awareness

**Time:** ~10-15 seconds per comparison

---

## 📝 Complete `.env` File Example

```bash
# =====================================================
# CLAUDE AI API KEY (Required)
# =====================================================
# Get from: https://console.anthropic.com/
# Click: API Keys → Create Key → Copy the sk-ant-... key
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB

# =====================================================
# OPTIONAL: OpenAI API KEY (for GPT Integration)
# =====================================================
# Only if you want to add GPT analysis alongside Claude
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx

# =====================================================
# SCRAPER CONFIGURATION
# =====================================================
# Choose: 'claude-agents' (AI-powered) or 'static' (fast)
SCRAPER_MODE=claude-agents

# =====================================================
# FLASK CONFIGURATION
# =====================================================
FLASK_ENV=development
FLASK_DEBUG=True

# =====================================================
# PERFORMANCE SETTINGS
# =====================================================
REQUEST_TIMEOUT=15
MAX_CONTENT_LENGTH=50000
```

---

## 🧪 Testing Your Configuration

### Run the Test Script:
```bash
cd /Users/alokyadav/Desktop/test

# Activate virtual environment
source venv/bin/activate

# Run tests
python test_installation.py
```

### What It Checks:
✓ All packages installed  
✓ .env file exists  
✓ API key is set correctly  
✓ API connectivity works  

---

## 🚀 Starting the Application

### 1. Activate Virtual Environment
```bash
cd /Users/alokyadav/Desktop/test
source venv/bin/activate
```

### 2. Run the App
```bash
python app.py
```

### Expected Output:
```
============================================================
Website Comparison Platform
============================================================
Scraper Mode: claude-agents
✓ AI-Powered Claude Agent Scraping Enabled
Flask running on: http://127.0.0.1:5000
Press Ctrl+C to quit
============================================================
```

### 3. Open Browser
Go to: **http://127.0.0.1:5000**

---

## ❓ Common Issues & Fixes

### Issue 1: "ANTHROPIC_API_KEY not set"

**Problem:** The .env file doesn't have your API key

**Solution:**
1. Open `.env` file in a text editor
2. Add your Claude API key
3. Restart the application

---

### Issue 2: "Invalid API Key"

**Problem:** The API key format is wrong

**Correct format should be:**
- Starts with `sk-ant-`
- Has 60+ characters
- No spaces or quotes around it

**Wrong:**
```
ANTHROPIC_API_KEY="sk-ant-xxxxx"  ❌ (quotes)
ANTHROPIC_API_KEY=sk-ant-xxxxx    ❌ (too short)
```

**Correct:**
```
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB
```

---

### Issue 3: Slow Scraping

**If using `claude-agents` mode, it's NORMAL:**
- Takes 30-60 seconds for each site
- Requires API calls to Claude
- Provides better analysis

**Speed it up:**
- Switch to `static` mode in `.env`
- But you'll lose business intelligence

---

### Issue 4: API Rate Limits

**Problem:** Too many requests too fast

**Solution:**
- Wait a few minutes between comparisons
- Claude API has rate limits

---

### Issue 5: Website Won't Scrape

**Possible reasons:**
1. Website is blocking scrapers
2. Website requires JavaScript (BeautifulSoup can't handle)
3. Website has bot detection
4. Internet connection issue

**Solutions:**
- Try a different website
- Check if website is accessible in browser
- Make sure internet is connected

---

## 🔒 Security Tips

### Do:
✅ Keep .env file private  
✅ Never commit .env to git  
✅ Use .gitignore (already included)  
✅ Rotate API keys occasionally  

### Don't:
❌ Don't share your API key  
❌ Don't paste key in chat/forums  
❌ Don't commit .env to version control  
❌ Don't use same key for multiple projects  

---

## 📞 Troubleshooting

### Check API Key is Valid:
```bash
source venv/bin/activate
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('ANTHROPIC_API_KEY'))"
```

Should output your API key starting with `sk-ant-`

---

## 📚 Additional Resources

- **Anthropic Console:** https://console.anthropic.com/
- **Claude Documentation:** https://docs.anthropic.com/
- **API Keys Help:** https://support.anthropic.com/

---

## 💡 Pro Tips

1. **Test Different Modes:**
   - Use `claude-agents` for detailed business analysis
   - Use `static` for quick comparisons during development

2. **Monitor API Usage:**
   - Check your Claude API usage dashboard
   - Each analysis call costs a small amount

3. **Environment Variables:**
   - You can also set via macOS environment:
   ```bash
   export ANTHROPIC_API_KEY=sk-ant-xxxxx
   ```

4. **Multiple Keys:**
   - Create different API keys for different projects
   - Easier to revoke if compromised

---

**Everything set up? Go to http://127.0.0.1:5000 and start comparing websites!** 🚀
