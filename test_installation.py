#!/usr/bin/env python3
"""
Quick test script to verify installation and API connectivity
"""
import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("\n" + "="*60)
    print("Testing Package Installation")
    print("="*60 + "\n")
    
    packages = {
        'flask': 'Flask',
        'requests': 'Requests',
        'bs4': 'BeautifulSoup4',
        'anthropic': 'Anthropic Client',
        'dotenv': 'Python Dotenv'
    }
    
    all_ok = True
    for import_name, display_name in packages.items():
        try:
            __import__(import_name)
            print(f"✓ {display_name:20} - OK")
        except ImportError as e:
            print(f"✗ {display_name:20} - MISSING")
            all_ok = False
    
    return all_ok


def test_env_file():
    """Test if .env file exists and API key is set"""
    print("\n" + "="*60)
    print("Testing Environment Configuration")
    print("="*60 + "\n")
    
    if not os.path.exists('.env'):
        print("✗ .env file not found")
        print("  → Run: cp .env.example .env")
        return False
    
    print("✓ .env file exists")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key or api_key == 'your_claude_api_key_here':
        print("✗ ANTHROPIC_API_KEY not set or invalid")
        print("  → Edit .env and add your Claude API key")
        return False
    
    print("✓ ANTHROPIC_API_KEY is set")
    print(f"  Key starts with: {api_key[:20]}...")
    
    return True


def test_api_connectivity():
    """Test if we can connect to Anthropic API"""
    print("\n" + "="*60)
    print("Testing API Connectivity")
    print("="*60 + "\n")
    
    try:
        from dotenv import load_dotenv
        from anthropic import Anthropic
        
        load_dotenv()
        
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key or api_key == 'your_claude_api_key_here':
            print("⚠ API key not configured correctly")
            return False
        
        client = Anthropic(api_key=api_key)
        print("✓ Anthropic client initialized successfully")
        
        # Try a simple test message
        print("  Testing API call...")
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=50,
            messages=[{
                "role": "user",
                "content": "Say 'API connection successful' briefly"
            }]
        )
        
        print("✓ API connection successful!")
        print(f"  Response: {response.content[0].text[:50]}...")
        return True
        
    except Exception as e:
        print(f"✗ API connection failed: {str(e)}")
        return False


def main():
    """Run all tests"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║ Website Comparison Platform - Installation Test       ║")
    print("╚" + "="*58 + "╝")
    
    # Change to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Run tests
    test1 = test_imports()
    test2 = test_env_file()
    test3 = False
    
    if test2:
        test3 = test_api_connectivity()
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60 + "\n")
    
    if test1:
        print("✓ All packages installed")
    else:
        print("✗ Some packages missing - run: /usr/bin/python3 -m pip install -r requirements.txt")
    
    if test2:
        print("✓ Environment configured")
    else:
        print("✗ Environment not configured - edit .env file")
    
    if test3:
        print("✓ API connectivity verified")
    else:
        print("✗ API connectivity failed - check API key")
    
    print("\n" + "="*60)
    
    if test1 and test2 and test3:
        print("✅ All systems ready! Run: /usr/bin/python3 app.py")
    else:
        print("⚠ Fix the issues above before running the application")
    
    print("="*60 + "\n")
    
    return 0 if (test1 and test2 and test3) else 1


if __name__ == '__main__':
    sys.exit(main())
