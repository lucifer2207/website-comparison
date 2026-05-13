# 🔍 Website Comparison Platform - AI-Powered Analysis

A Python-based web platform that compares your website with competitors using AI-powered analysis with Claude. Get detailed insights on what's missing, why you're lagging, and actionable recommendations for improvement.

## 🚀 Features

✅ **Website Scraping** - Automatically extracts content, structure, and metadata from websites  
✅ **AI-Powered Analysis** - Uses Claude AI to compare and analyze websites  
✅ **Detailed Reports** - Get comprehensive comparison reports with insights  
✅ **Actionable Recommendations** - Receive specific, prioritized recommendations  
✅ **Beautiful UI** - Modern, responsive web interface  
✅ **Fast & Reliable** - Efficient content extraction and analysis

## 📋 Prerequisites

- Python 3.8+
- Claude API Key (from Anthropic)
- Internet connection

## 🔧 Installation & Setup

### 1. Clone or Navigate to Project

```bash
cd /Users/alokyadav/Desktop/test
```

### 2. Create Environment File

Copy the example environment file:

```bash
cp .env.example .env
```

### 3. Add Your Claude API Key

Get your API key from [Anthropic](https://console.anthropic.com/):

```bash
# Edit .env file
# Replace 'your_claude_api_key_here' with your actual API key
nano .env
```

**.env file should look like:**
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx
FLASK_ENV=development
FLASK_DEBUG=True
```

### 4. Install Dependencies

Dependencies are already installed, but if needed run:

```bash
/usr/bin/python3 -m pip install -r requirements.txt
```

## 🎯 Running the Application

Start the Flask server:

```bash
/usr/bin/python3 app.py
```

You'll see:
```
============================================================
Website Comparison Platform
============================================================
Flask running on: http://127.0.0.1:5000
Press Ctrl+C to quit
============================================================
```

### 🌐 Access the Platform

Open your browser and go to:
```
http://127.0.0.1:5000
```

## 📊 How to Use

1. **Enter Your Website URL**
   - Example: `https://mywebsite.com` or just `mywebsite.com`

2. **Enter Competitor Website URL**
   - Example: `https://competitor.com`

3. **Click "Analyze & Compare"**
   - Platform will scrape both websites
   - Claude AI will analyze and compare them
   - This takes 30-45 seconds

4. **Review Results**
   - Initial Analysis - Overview of both sites
   - Critical Gaps - What you're missing
   - Why You're Lagging - Specific reasons
   - Detailed Insights - Actionable recommendations
   - Priority Action Plan - What to do first

5. **Download Report**
   - Save the report as a text file for reference

## 📁 Project Structure

```
test/
├── app.py                 # Main Flask application
├── scraper.py            # Website scraping module
├── analyzer.py           # Claude AI analysis module
├── config.py             # Configuration settings
├── utils.py              # Utility functions
├── requirements.txt      # Python dependencies
├── .env                  # API keys (CREATE THIS)
├── .env.example          # Example environment file
├── templates/
│   └── index.html        # Frontend UI
└── README.md             # This file
```

## 🔑 API Key Setup

### Get Your Claude API Key:

1. Go to [Anthropic Console](https://console.anthropic.com/)
2. Sign up or log in
3. Click on "API Keys" in the left sidebar
4. Click "Create Key"
5. Copy the key
6. Paste it in your `.env` file

## 🛠️ Technical Details

### Scraped Website Data:
- Page title and meta descriptions
- Navigation structure
- Headings and content
- Internal and external links
- Images and media
- Features and benefits
- Contact information

### AI Analysis Includes:
- What you're doing well
- What competitors are doing well
- Critical gaps and missing elements
- Why competitors might be ahead
- Specific, actionable recommendations
- Priority action plan

## 🐛 Troubleshooting

### "ANTHROPIC_API_KEY not set"
- Create `.env` file in project root
- Add valid API key: `ANTHROPIC_API_KEY=sk-ant-xxx`

### "Connection error - unable to reach website"
- Check website URL is correct
- Check internet connection
- Website might be blocking scraper

### "Request timeout"
- Website is slow to respond
- Try again or try a different website

### Port 5000 already in use
- Kill the process: `lsof -ti:5000 | xargs kill -9`
- Or use different port: `flask run --port 5001`

## 📝 Example Usage

```
Your Website: https://mybusiness.com
Competitor: https://competitor.com

Analysis Results:
- Your site is missing 5+ key service pages
- Competitor has 40+ internal links vs your 12
- Their blog has 3x more content
- Missing customer testimonials
- No clear pricing information
- Lack of CTA buttons

Recommendations:
1. Add service/product pages (HIGH PRIORITY)
2. Create customer testimonials page (HIGH)
3. Add clear pricing information (MEDIUM)
4. Increase internal linking structure (MEDIUM)
5. Start blog with regular content (LOW)
```

## 🔒 Security Notes

- Never commit `.env` file with real API keys
- Use `.gitignore` to exclude `.env`
- API keys are kept secure in your .env file
- Website scraping respects robots.txt

## 📞 Support

For issues with:
- **Claude API**: Visit [Anthropic Support](https://support.anthropic.com/)
- **Python errors**: Check Python version (3.8+)
- **Website scraping**: Check if website is accessible in browser

## 📖 Additional Resources

- [Anthropic Documentation](https://docs.anthropic.com/)
- [Claude Models](https://docs.anthropic.com/claude/reference/getting-started-with-the-api)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/)

## 📄 License

This project is provided as-is for personal use.

---

**Built with Python, Flask, and Claude AI** ✨
