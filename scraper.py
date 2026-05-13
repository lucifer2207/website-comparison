"""
Web scraper module to extract content from websites
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from config import Config


class WebsiteScraper:
    """Scrapes and extracts content from websites"""
    
    def __init__(self):
        self.headers = Config.HEADERS
        self.timeout = Config.TIMEOUT
        self.max_content = Config.MAX_CONTENT_LENGTH
    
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
    
    def scrape_website(self, url):
        """
        Scrape website and extract meaningful content
        
        Args:
            url (str): Website URL
            
        Returns:
            dict: Contains website data or error information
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
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            # Parse content
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract data
            data = {
                'success': True,
                'url': url,
                'title': self._extract_title(soup),
                'meta_description': self._extract_meta_description(soup),
                'headings': self._extract_headings(soup),
                'main_content': self._extract_main_content(soup),
                'links': self._extract_links(soup, url),
                'images': self._extract_images(soup),
                'features': self._extract_features(soup),
                'contact_info': self._extract_contact_info(soup),
                'navigation': self._extract_navigation(soup),
            }
            
            return data
            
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
    
    def _extract_title(self, soup):
        """Extract page title"""
        title_tag = soup.find('title')
        return title_tag.get_text().strip() if title_tag else 'N/A'
    
    def _extract_meta_description(self, soup):
        """Extract meta description"""
        meta = soup.find('meta', attrs={'name': 'description'})
        return meta.get('content', 'N/A') if meta else 'N/A'
    
    def _extract_headings(self, soup):
        """Extract all headings"""
        headings = {}
        for level in [1, 2, 3]:
            tag = f'h{level}'
            headings[tag] = [h.get_text().strip() for h in soup.find_all(tag)]
        return headings
    
    def _extract_main_content(self, soup):
        """Extract main content"""
        # Remove script and style elements
        for script in soup(['script', 'style']):
            script.decompose()
        
        # Get text
        text = soup.get_text(separator='\n', strip=True)
        
        # Limit content
        if len(text) > self.max_content:
            text = text[:self.max_content] + '...'
        
        return text
    
    def _extract_links(self, soup, base_url):
        """Extract all links"""
        links = {
            'internal': [],
            'external': []
        }
        
        for link in soup.find_all('a', href=True):
            href = link.get('href')
            if href.startswith('/') or href.startswith(base_url):
                links['internal'].append({
                    'text': link.get_text().strip(),
                    'href': href
                })
            elif href.startswith('http'):
                links['external'].append({
                    'text': link.get_text().strip(),
                    'href': href
                })
        
        return links
    
    def _extract_images(self, soup):
        """Extract image information"""
        images = []
        for img in soup.find_all('img'):
            images.append({
                'src': img.get('src', 'N/A'),
                'alt': img.get('alt', 'N/A'),
            })
        
        return images[:20]  # Limit to first 20 images
    
    def _extract_features(self, soup):
        """Extract key features mentioned on page"""
        features = []
        
        # Look for common feature containers
        for feature_div in soup.find_all(['div', 'section'], class_=lambda x: x and any(
            keyword in x.lower() for keyword in ['feature', 'service', 'benefit', 'why-us']
        )):
            text = feature_div.get_text().strip()
            if text:
                features.append(text[:200])  # Limit each feature
        
        return features[:10]  # Limit to 10 features
    
    def _extract_contact_info(self, soup):
        """Extract contact information"""
        contact = {
            'email': [],
            'phone': [],
            'address': []
        }
        
        text = soup.get_text()
        
        # Simple email extraction
        import re
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
        contact['email'] = list(set(emails))[:5]
        
        return contact
    
    def _extract_navigation(self, soup):
        """Extract navigation menu items"""
        nav_items = []
        
        # Look for nav elements
        nav = soup.find(['nav', 'header'])
        if nav:
            for link in nav.find_all('a'):
                text = link.get_text().strip()
                if text:
                    nav_items.append(text)
        
        return nav_items[:15]  # Limit to 15 items
