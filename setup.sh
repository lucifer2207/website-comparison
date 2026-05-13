#!/bin/bash
# Setup script for Website Comparison Platform

echo "=========================================="
echo "Website Comparison Platform - Setup"
echo "=========================================="
echo ""

# Check Python version
PYTHON_VERSION=$(/usr/bin/python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $PYTHON_VERSION"

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠ .env file not found"
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠ IMPORTANT: You need to:"
    echo "  1. Get your Claude API key from https://console.anthropic.com/"
    echo "  2. Edit .env file and add your API key:"
    echo "     nano .env"
    echo "  3. Replace 'your_claude_api_key_here' with actual key"
else
    echo "✓ .env file exists"
fi

# Check if dependencies are installed
echo ""
echo "Checking dependencies..."
/usr/bin/python3 -c "import flask; print('✓ Flask installed')" 2>/dev/null || echo "✗ Flask missing"
/usr/bin/python3 -c "import requests; print('✓ Requests installed')" 2>/dev/null || echo "✗ Requests missing"
/usr/bin/python3 -c "import bs4; print('✓ BeautifulSoup4 installed')" 2>/dev/null || echo "✗ BeautifulSoup4 missing"
/usr/bin/python3 -c "import anthropic; print('✓ Anthropic installed')" 2>/dev/null || echo "✗ Anthropic missing"

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Edit .env and add your Claude API key"
echo "2. Run: /usr/bin/python3 app.py"
echo "3. Open: http://127.0.0.1:5000"
echo ""
