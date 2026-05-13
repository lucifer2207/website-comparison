"""
Utility functions for the platform
"""
import re
from datetime import datetime


def is_valid_website_url(url):
    """Validate website URL"""
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain
        r'localhost|'  # localhost
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # or IP
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return re.match(url_pattern, url) is not None


def format_analysis_for_display(analysis):
    """Format OpenAI analysis results for HTML display"""
    
    if not analysis.get('success'):
        return f"<div class='error'><h3>Error:</h3><p>{analysis.get('error', 'Unknown error')}</p></div>"
    
    html = f"""
    <div class='analysis-result'>
        <h2>🔍 Website Comparison Analysis - Business Perspective</h2>
        <p class='urls'>
            <strong>Your Website:</strong> <a href='{analysis.get('user_website_url')}' target='_blank'>{analysis.get('user_website_url')}</a><br>
            <strong>Competitor Website:</strong> <a href='{analysis.get('competitor_website_url')}' target='_blank'>{analysis.get('competitor_website_url')}</a>
        </p>
        
        <div class='analysis-section'>
            <h3>📊 COMPREHENSIVE ANALYSIS</h3>
            <div class='content'>
                {format_text_to_html(analysis.get('comprehensive_analysis', ''))}
            </div>
        </div>
        
        <div class='analysis-section'>
            <h3>💼 BUSINESS COMPARISON</h3>
            <div class='content'>
                {format_text_to_html(analysis.get('business_comparison', ''))}
            </div>
        </div>
        
        <div class='analysis-section'>
            <h3>⚠️ CRITICAL GAPS ANALYSIS</h3>
            <div class='content'>
                {format_text_to_html(analysis.get('gap_analysis', ''))}
            </div>
        </div>
        
        <div class='analysis-section'>
            <h3>🎯 STRATEGIC RECOMMENDATIONS</h3>
            <div class='content'>
                {format_text_to_html(analysis.get('strategic_recommendations', ''))}
            </div>
        </div>
        
        <div class='metadata'>
            <small>
                Model: {analysis.get('model_used', 'GPT-4')}<br>
                Analysis Method: {analysis.get('scraper_mode', 'OpenAI GPT')}
            </small>
        </div>
    </div>
    """
    
    return html


def format_text_to_html(text):
    """Convert plain text to formatted HTML with line breaks and basic formatting"""
    if not text:
        return ""
    
    # Escape HTML
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    
    # Convert numbered lists
    text = re.sub(r'^(\d+)\.\s', r'<li class="numbered">\1. ', text, flags=re.MULTILINE)
    text = re.sub(r'</li>\n(?!\d+\.)', r'</li>\n', text)
    
    # Convert line breaks
    text = text.replace('\n', '<br>')
    
    # Bold text within **
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    
    return text


def get_timestamp():
    """Get current timestamp"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def sanitize_url(url):
    """Sanitize URL for display"""
    url = url.strip()
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    return url
