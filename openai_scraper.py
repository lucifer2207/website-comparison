"""
OpenAI-Powered Intelligent Website Scraper using GPT
Provides intelligent, context-aware scraping with business analysis
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from config import Config
from openai import OpenAI
import json


class OpenAIScraperAgent:
    """Uses OpenAI GPT with function calling for intelligent website scraping"""
    
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.headers = Config.HEADERS
        self.timeout = Config.TIMEOUT
        self.max_content = Config.MAX_CONTENT_LENGTH
        self.model = "gpt-4o"  # Using GPT-4 for best analysis
    
    def is_valid_url(self, url):
        """Validate URL format"""
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except Exception:
            return False
    
    def normalize_url(self, url):
        """Normalize URL by adding scheme if missing"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        return url
    
    def scrape_website_intelligent(self, url):
        """
        Scrape website using OpenAI GPT with business intelligence
        
        Args:
            url (str): Website URL
            
        Returns:
            dict: Comprehensive website analysis with business context
        """
        try:
            # Normalize and validate URL
            url = self.normalize_url(url)
            if not self.is_valid_url(url):
                return {
                    'success': False,
                    'error': 'Invalid URL format',
                    'url': url
                }
            
            # Make request
            print(f"  Fetching content from {url}...")
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            # Parse content
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic data
            basic_data = self._extract_basic_data(soup, url)
            
            # Use GPT to analyze with business context
            print(f"  Analyzing with GPT...")
            gpt_analysis = self._run_gpt_analysis(basic_data, soup)
            
            return {
                'success': True,
                'url': url,
                'basic_data': basic_data,
                'gpt_analysis': gpt_analysis,
                'data_source': 'openai-gpt'
            }
            
        except requests.exceptions.Timeout:
            return {
                'success': False,
                'error': 'Request timeout - website took too long to respond',
                'url': url
            }
        except requests.exceptions.ConnectionError:
            return {
                'success': False,
                'error': 'Connection error - unable to reach website',
                'url': url
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'Error scraping website: {str(e)}',
                'url': url
            }
    
    def _extract_basic_data(self, soup, url):
        """Extract basic website data"""
        return {
            'url': url,
            'title': soup.find('title').get_text().strip() if soup.find('title') else 'N/A',
            'meta_description': self._get_meta_description(soup),
            'headings': self._extract_headings(soup),
            'images_count': len(soup.find_all('img')),
            'links': self._extract_links(soup),
            'forms_count': len(soup.find_all('form')),
            'text_content': soup.get_text()[:3000],
            'html_preview': str(soup)[:2000]
        }
    
    def _get_meta_description(self, soup):
        """Extract meta description"""
        meta = soup.find('meta', attrs={'name': 'description'})
        return meta.get('content', 'N/A') if meta else 'N/A'
    
    def _extract_headings(self, soup):
        """Extract headings structure"""
        return {
            'h1': [h.get_text().strip() for h in soup.find_all('h1', limit=5)],
            'h2': [h.get_text().strip() for h in soup.find_all('h2', limit=5)],
            'h3': [h.get_text().strip() for h in soup.find_all('h3', limit=5)]
        }
    
    def _extract_links(self, soup):
        """Extract link information"""
        links = {'internal': [], 'external': []}
        for link in soup.find_all('a', href=True)[:20]:
            href = link.get('href')
            text = link.get_text().strip()
            if text:
                if href.startswith('/') or href.startswith('http'):
                    if href.startswith('/'):
                        links['internal'].append({'text': text, 'href': href})
                    else:
                        links['external'].append({'text': text, 'href': href})
        return links
    
    def _run_gpt_analysis(self, basic_data, soup):
        """Use GPT to perform intelligent business analysis"""
        try:
            analysis_prompt = f"""
Analyze this website from a BUSINESS INTELLIGENCE perspective:

WEBSITE DATA:
- URL: {basic_data['url']}
- Title: {basic_data['title']}
- Meta Description: {basic_data['meta_description']}
- Main Headings: {basic_data['headings']['h1']}
- Images: {basic_data['images_count']}
- Forms: {basic_data['forms_count']}
- Text Sample: {basic_data['text_content'][:800]}

ANALYZE AND PROVIDE:
1. BUSINESS VALUE PROPOSITION - What problem does this site solve? What's their unique angle?
2. TARGET AUDIENCE - Who are they trying to reach?
3. CONVERSION ELEMENTS - CTAs, forms, pricing, testimonials present?
4. TRUST SIGNALS - Security badges, reviews, certifications visible?
5. CONTENT STRENGTH - Is content comprehensive? Outdated?
6. USER EXPERIENCE - Navigation quality? Mobile friendly signs?
7. COMPETITIVE POSITIONING - What makes them stand out?
8. CRITICAL GAPS - What's missing from business perspective?
9. MARKETING APPROACH - What's their go-to-market strategy?
10. REVENUE MODEL INDICATORS - How do they make money?

Provide structured, actionable insights focusing on BUSINESS IMPACT not technical details.
"""
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{
                    "role": "user",
                    "content": analysis_prompt
                }],
                temperature=0.7,
                max_tokens=1500
            )
            
            return {
                'analysis': response.choices[0].message.content,
                'tokens_used': response.usage.total_tokens,
                'model': self.model
            }
            
        except Exception as e:
            return {
                'error': f'GPT analysis failed: {str(e)}',
                'analysis': 'Unable to perform AI analysis'
            }
