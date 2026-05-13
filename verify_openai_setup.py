#!/usr/bin/env python3
"""
Verify OpenAI Setup - Check if everything works with OpenAI GPT
"""
import sys
import os

def test_openai_setup():
    """Test OpenAI configuration and connectivity"""
    print("\n" + "="*60)
    print("OpenAI Setup Verification")
    print("="*60 + "\n")
    
    # Test 1: Check environment file
    print("1️⃣  Checking .env file...")
    if not os.path.exists('.env'):
        print("❌ .env file not found")
        return False
    print("✓ .env file exists")
    
    # Test 2: Load environment
    from dotenv import load_dotenv
    load_dotenv()
    print("✓ Environment loaded")
    
    # Test 3: Check API keys
    print("\n2️⃣  Checking OpenAI API Keys...")
    api_key_1 = os.getenv('OPENAI_API_KEY_1')
    api_key_2 = os.getenv('OPENAI_API_KEY_2')
    
    if not api_key_1:
        print("❌ OPENAI_API_KEY_1 not set")
        return False
    print(f"✓ OPENAI_API_KEY_1 found: {api_key_1[:20]}...")
    
    if not api_key_2:
        print("❌ OPENAI_API_KEY_2 not set")
        return False
    print(f"✓ OPENAI_API_KEY_2 found: {api_key_2[:20]}...")
    
    # Test 4: Check Python packages
    print("\n3️⃣  Checking Python packages...")
    packages = {
        'flask': 'Flask',
        'requests': 'Requests',
        'bs4': 'BeautifulSoup4',
        'openai': 'OpenAI',
        'dotenv': 'Python Dotenv'
    }
    
    all_ok = True
    for import_name, display_name in packages.items():
        try:
            __import__(import_name)
            print(f"✓ {display_name}")
        except ImportError:
            print(f"❌ {display_name} - NOT INSTALLED")
            all_ok = False
    
    if not all_ok:
        return False
    
    # Test 5: Test OpenAI connectivity
    print("\n4️⃣  Testing OpenAI API connectivity...")
    try:
        from openai import OpenAI
        
        # Use first API key
        client = OpenAI(api_key=api_key_1)
        print("✓ OpenAI client created")
        
        # Test API call
        print("  Sending test request to OpenAI...")
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": "Say 'OpenAI connection successful' very briefly"}],
            max_tokens=20
        )
        
        print(f"✓ OpenAI API connected!")
        print(f"  Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"❌ OpenAI connection failed: {str(e)}")
        return False
    
    # Test 6: Check custom modules
    print("\n5️⃣  Checking custom modules...")
    try:
        from openai_scraper import OpenAIScraperAgent
        print("✓ OpenAIScraperAgent imported")
        
        from openai_analyzer import OpenAIAnalyzer
        print("✓ OpenAIAnalyzer imported")
        
    except ImportError as e:
        print(f"❌ Module import failed: {str(e)}")
        return False
    
    return True


def main():
    """Run verification"""
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    if test_openai_setup():
        print("\n" + "="*60)
        print("✅ ALL CHECKS PASSED - SYSTEM READY!")
        print("="*60)
        print("\nYou're ready to run the application:")
        print("  python app.py")
        print("\nThen open:")
        print("  http://127.0.0.1:5000\n")
        return 0
    else:
        print("\n" + "="*60)
        print("❌ VERIFICATION FAILED")
        print("="*60)
        print("\nFix the issues above and try again.\n")
        return 1


if __name__ == '__main__':
    sys.exit(main())
