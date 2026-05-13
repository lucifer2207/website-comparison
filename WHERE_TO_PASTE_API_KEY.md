# 🔑 WHERE TO PASTE YOUR API KEY - Visual Guide

## 📍 Location #1: The .env File

This is the MAIN file where your API key goes:

```
/Users/alokyadav/Desktop/test/.env
```

---

## 📋 Step-by-Step: Adding Your API Key

### Step 1: Get API Key
Go to: https://console.anthropic.com/
- Sign in
- Click "API Keys"
- Click "Create Key"
- Copy the key (looks like: `sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB`)

### Step 2: Open .env File

Open terminal and run:
```bash
nano /Users/alokyadav/Desktop/test/.env
```

### Step 3: Find API Key Line

You'll see this:
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx
```

### Step 4: Replace xxxxx Part

Change from:
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx
```

Change to (paste your actual key):
```
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB
```

### Step 5: Save File

Press: `Ctrl + X` then `Y` then `Enter`

---

## ✅ Verification

### Quick Check:
```bash
cd /Users/alokyadav/Desktop/test
source venv/bin/activate
python -c "from dotenv import load_dotenv; import os; load_dotenv(); key = os.getenv('ANTHROPIC_API_KEY'); print('✓ Key Set!' if key and key.startswith('sk-ant-') else '❌ Key Missing!')"
```

---

## 📝 The .env File Content

Your complete `.env` file should look like:

```bash
# =====================================================
# CLAUDE AI API KEY (Primary - Required)
# =====================================================
# 👇 PASTE YOUR KEY HERE 👇
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB

# =====================================================
# OPTIONAL: OpenAI API KEY (for GPT Integration)
# =====================================================
# Skip this if you only have Claude key
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx

# =====================================================
# SCRAPER CONFIGURATION
# =====================================================
# Choose: 'claude-agents' or 'static'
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

## 🎯 Quick Reference

### What File?
- **File:** `/Users/alokyadav/Desktop/test/.env`
- **What to edit:** The `ANTHROPIC_API_KEY=` line

### What to Add?
- **Your Claude API Key**
- **Format:** `sk-ant-[60+ characters]`
- **No quotes needed**

### How to Edit?
```bash
# Option 1: Nano (easy)
nano /Users/alokyadav/Desktop/test/.env

# Option 2: VS Code (visual)
# Open file browser, navigate to .env, edit it

# Option 3: Terminal
code /Users/alokyadav/Desktop/test/.env
```

---

## ⚠️ Common Mistakes

### ❌ WRONG - These will NOT work:

```bash
ANTHROPIC_API_KEY="sk-ant-xxxxx"        # ❌ Extra quotes
ANTHROPIC_API_KEY='sk-ant-xxxxx'        # ❌ Single quotes  
ANTHROPIC_API_KEY=sk-ant-xxxxx          # ❌ Too short
ANTHROPIC_API_KEY=sk-proj-xxxxx         # ❌ Wrong prefix
ANTHROPIC_API_KEY = sk-ant-xxxxx        # ❌ Spaces around =
```

### ✅ RIGHT - Do this:

```bash
ANTHROPIC_API_KEY=sk-ant-v6mC8px9q2kL3nPqR5tU8wXyZ9aB
```

---

## 🔄 Where Keys Are Used

### In Your Code:
- `app.py` - Reads from .env
- `config.py` - Validates the key
- `analyzer.py` - Uses it to call Claude API
- `agent_scraper.py` - Uses it for intelligent scraping

### They read it like:
```python
import os
from dotenv import load_dotenv

load_dotenv()  # Loads .env file
api_key = os.getenv('ANTHROPIC_API_KEY')  # Gets your key
```

---

## 🧪 Test It Works

### Test 1: Check Key is Set
```bash
source venv/bin/activate
python
```

Then in Python:
```python
from dotenv import load_dotenv
import os
load_dotenv()
print(os.getenv('ANTHROPIC_API_KEY'))
```

Should print your key starting with `sk-ant-`

### Test 2: Run Full Test
```bash
source venv/bin/activate
python test_installation.py
```

Should show:
```
✓ ANTHROPIC_API_KEY is set
✓ API connection successful!
```

---

## 💡 Pro Tips

1. **After editing .env:**
   - Don't need to restart VS Code
   - DO need to restart `app.py`

2. **Multiple Projects:**
   - Create separate API keys for each
   - Easier to track usage and revoke if needed

3. **Sharing Code:**
   - NEVER share .env file
   - Use .env.example template instead
   - .gitignore already excludes .env ✓

4. **Environment:**
   - .env is for LOCAL development
   - For production, use environment variables
   - Example: `export ANTHROPIC_API_KEY=sk-ant-...`

---

## 🆘 Troubleshooting

### Issue: "ANTHROPIC_API_KEY not set"

**Diagnosis:**
```bash
cat /Users/alokyadav/Desktop/test/.env | grep ANTHROPIC_API_KEY
```

**Should show:**
```
ANTHROPIC_API_KEY=sk-ant-YOUR_KEY_HERE
```

**If empty or has xxxxx, fix it!**

---

### Issue: Still not working after adding key

**Solution 1: Restart Flask**
```bash
# Stop the app (Ctrl+C)
# Then restart:
python app.py
```

**Solution 2: Check file permissions**
```bash
ls -la /Users/alokyadav/Desktop/test/.env
```

**Solution 3: Verify key format**
```bash
python -c "import os; key = os.getenv('ANTHROPIC_API_KEY'); print('VALID' if key and key.startswith('sk-ant-') and len(key) > 50 else 'INVALID')"
```

---

## ✨ You're All Set!

Once you've:
1. ✅ Created .env file
2. ✅ Added your Claude API key
3. ✅ Verified it works

Run:
```bash
python app.py
```

Open: http://127.0.0.1:5000

**Start comparing websites!** 🚀

---

## 📚 Related Docs

- [QUICK_START.md](./QUICK_START.md) - Quick start guide
- [README.md](./README.md) - Full documentation
- [API_KEYS_SETUP.md](./API_KEYS_SETUP.md) - Detailed API setup

---

**Any questions? Check the docs or try running `python test_installation.py`** 💪
