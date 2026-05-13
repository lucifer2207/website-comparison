"""
Website Comparison Platform using OpenAI GPT
Powered by OpenAI for intelligent business analysis
"""
from flask import Flask, render_template, request, jsonify
import json
from config import Config
from openai_scraper import OpenAIScraperAgent
from openai_analyzer import OpenAIAnalyzer
from utils import sanitize_url, format_analysis_for_display

app = Flask(__name__)
app.config.from_object(Config)

# Initialize OpenAI modules
print("Initializing OpenAI modules...")
try:
    scraper = OpenAIScraperAgent()
    analyzer = OpenAIAnalyzer()
    print("✓ OpenAI Scraper initialized")
    print("✓ OpenAI Analyzer initialized")
except Exception as e:
    print(f"❌ Error initializing OpenAI: {str(e)}")
    raise


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html', scraper_type="OpenAI GPT-4 (Intelligent)")


@app.route('/api/compare', methods=['POST'])
def compare_websites():
    """API endpoint to compare two websites using OpenAI"""
    try:
        data = request.get_json()
        
        # Validate input
        user_website_url = data.get('user_website', '').strip()
        competitor_website_url = data.get('competitor_website', '').strip()
        
        if not user_website_url or not competitor_website_url:
            return jsonify({
                'success': False,
                'error': 'Both website URLs are required'
            }), 400
        
        # Sanitize URLs
        user_website_url = sanitize_url(user_website_url)
        competitor_website_url = sanitize_url(competitor_website_url)
        
        # Check if same website
        if user_website_url == competitor_website_url:
            return jsonify({
                'success': False,
                'error': 'Please enter two different websites to compare'
            }), 400
        
        # Scrape websites with OpenAI
        print(f"\n{'='*60}")
        print(f"Scraping user website: {user_website_url}")
        user_website = scraper.scrape_website_intelligent(user_website_url)
        
        print(f"Scraping competitor website: {competitor_website_url}")
        competitor_website = scraper.scrape_website_intelligent(competitor_website_url)
        
        # Analyze websites with OpenAI
        print(f"Running comprehensive analysis with OpenAI GPT...")
        analysis = analyzer.analyze_websites_comprehensive(user_website, competitor_website)
        
        if analysis.get('success'):
            print(f"✓ Analysis complete!\n{'='*60}\n")
            return jsonify({
                'success': True,
                'analysis': analysis,
                'html': format_analysis_for_display(analysis),
                'scraper_mode': 'openai-gpt'
            })
        else:
            return jsonify(analysis), 500
            
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500


@app.route('/api/quick-check', methods=['POST'])
def quick_check():
    """Quick comparison without detailed analysis"""
    try:
        data = request.get_json()
        
        user_website_url = data.get('user_website', '').strip()
        competitor_website_url = data.get('competitor_website', '').strip()
        
        if not user_website_url or not competitor_website_url:
            return jsonify({
                'success': False,
                'error': 'Both website URLs are required'
            }), 400
        
        user_website_url = sanitize_url(user_website_url)
        competitor_website_url = sanitize_url(competitor_website_url)
        
        user_website = scraper.scrape_website_intelligent(user_website_url)
        competitor_website = scraper.scrape_website_intelligent(competitor_website_url)
        
        # Get quick summary
        user_title = user_website.get('basic_data', {}).get('title', 'Your Website')
        competitor_title = competitor_website.get('basic_data', {}).get('title', 'Competitor')
        
        return jsonify({
            'success': True,
            'summary': "Quick check complete. Run full analysis for detailed insights.",
            'user_name': user_title,
            'competitor_name': competitor_title
        })
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'scraper_mode': 'openai-gpt',
        'model': 'GPT-4'
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Page not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("WEBSITE COMPARISON PLATFORM - OpenAI GPT-Powered")
    print("=" * 60)
    print(f"Model: GPT-4")
    print(f"Scraper: OpenAI Intelligent Agent")
    print(f"Analysis: Business Perspective")
    print(f"Flask running on: http://127.0.0.1:5000")
    print("Press Ctrl+C to quit")
    print("=" * 60 + "\n")
    app.run(debug=True, port=5000)
