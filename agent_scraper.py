"""
AI-Powered Agent-Based Website Scraper using Claude with Tool Use
Provides intelligent, context-aware scraping instead of just static parsing
"""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from config import Config
from anthropic import Anthropic
import json


class ClaudeAgentScraper:
    """Uses Claude AI agents with tool use for intelligent website scraping"""
    
    def __init__(self):
        self.client = Anthropic()
        self.headers = Config.HEADERS
        self.timeout = Config.TIMEOUT
        self.max_content = Config.MAX_CONTENT_LENGTH
    
    def _define_tools(self):
        """Define tools available for Claude agent"""
        return [
            {
                "name": "extract_business_value",
                "description": "Extract business value proposition, main offerings, and competitive advantages from website content",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "content": {
                            "type": "string",
                            "description": "Website content to analyze"
                        },
                        "focus_areas": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Areas to focus on (e.g., pricing, features, testimonials)"
                        }
                    },
                    "required": ["content"]
                }
            },
            {
                "name": "identify_business_elements",
                "description": "Identify key business elements like CTA buttons, forms, testimonials, case studies, pricing info",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "html_content": {
                            "type": "string",
                            "description": "Raw HTML content to analyze"
                        },
                        "element_types": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Types of elements to look for"
                        }
                    },
                    "required": ["html_content"]
                }
            },
            {
                "name": "analyze_conversion_paths",
                "description": "Analyze user journey and conversion optimization elements",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "navigation": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Website navigation structure"
                        },
                        "cta_elements": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Call-to-action elements found"
                        }
                    },
                    "required": ["navigation"]
                }
            }
        ]
    
    def _process_tool_call(self, tool_name, tool_input):
        """Process tool calls from Claude agent"""
        if tool_name == "extract_business_value":
            return self._extract_business_value(tool_input)
        elif tool_name == "identify_business_elements":
            return self._identify_business_elements(tool_input)
        elif tool_name == "analyze_conversion_paths":
            return self._analyze_conversion_paths(tool_input)
        else:
            return {"error": f"Unknown tool: {tool_name}"}
    
    def _extract_business_value(self, tool_input):
        """Extract business value and offerings"""
        content = tool_input.get("content", "")
        
        # Basic analysis
        result = {
            "value_propositions": [],
            "target_audience": "",
            "main_offerings": [],
            "pricing_mentioned": content.count("$") > 0 or "price" in content.lower(),
            "trust_signals": []
        }
        
        # Look for trust signals
        trust_keywords = ["trusted", "award", "certified", "verified", "secure", "guarantee"]
        for keyword in trust_keywords:
            if keyword.lower() in content.lower():
                result["trust_signals"].append(keyword)
        
        return result
    
    def _identify_business_elements(self, tool_input):
        """Identify key business elements in HTML"""
        html_content = tool_input.get("html_content", "")
        
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            
            result = {
                "cta_buttons": [],
                "forms": [],
                "testimonials": [],
                "case_studies": [],
                "pricing_sections": [],
                "contact_info": None
            }
            
            # Find buttons
            buttons = soup.find_all(['button', 'a'], class_=lambda x: x and any(
                word in x.lower() for word in ['btn', 'button', 'cta', 'action', 'click', 'start']
            ))
            result["cta_buttons"] = [b.get_text().strip() for b in buttons[:5]]
            
            # Find forms
            forms = soup.find_all('form')
            result["forms"] = [str(f.get('action', 'unknown')) for f in forms[:3]]
            
            # Find testimonials
            testimonial_sections = soup.find_all(class_=lambda x: x and 'testimonial' in x.lower())
            result["testimonials"] = len(testimonial_sections) > 0
            
            # Find pricing
            pricing_sections = soup.find_all(class_=lambda x: x and 'price' in x.lower())
            result["pricing_sections"] = len(pricing_sections) > 0
            
            return result
        except Exception as e:
            return {"error": str(e)}
    
    def _analyze_conversion_paths(self, tool_input):
        """Analyze conversion and user journey"""
        navigation = tool_input.get("navigation", [])
        cta_elements = tool_input.get("cta_elements", [])
        
        return {
            "navigation_items": len(navigation),
            "cta_count": len(cta_elements),
            "conversion_clarity": len(cta_elements) > 0,
            "navigation_quality": "good" if len(navigation) > 3 else "limited"
        }
    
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
    
    def scrape_website_with_agents(self, url):
        """
        Scrape website using Claude AI agents for intelligent extraction
        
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
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            # Parse content
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic data
            basic_data = {
                'url': url,
                'title': soup.find('title').get_text().strip() if soup.find('title') else 'N/A',
                'meta_description': self._extract_meta_description(soup),
                'html_content': str(response.content)[:10000],  # Limit for API
                'text_content': soup.get_text()[:5000],
                'navigation': [a.get_text().strip() for a in soup.find_all('a', limit=20)],
                'images': len(soup.find_all('img')),
            }
            
            # Use Claude agent to analyze with business context
            agent_analysis = self._run_agent_analysis(basic_data, soup)
            
            return {
                'success': True,
                'url': url,
                'basic_info': basic_data,
                'agent_analysis': agent_analysis,
                'data_source': 'claude-agents'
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
    
    def _run_agent_analysis(self, basic_data, soup):
        """Run Claude agent to analyze website with business context"""
        try:
            # Initial prompt to start agent
            initial_message = f"""
Analyze this website with business intelligence perspective:

Website: {basic_data.get('url')}
Title: {basic_data.get('title')}
Description: {basic_data.get('meta_description')}

Please use the available tools to:
1. Extract business value statements and offerings
2. Identify key business conversion elements (CTAs, forms, testimonials)
3. Analyze conversion paths and user journey

Provide insights about:
- What business problems does this site solve?
- What are the main value propositions?
- How strong are their conversion elements?
- What could be improved from a business perspective?
"""
            
            messages = [{"role": "user", "content": initial_message}]
            tools = self._define_tools()
            
            # Agentic loop
            max_iterations = 3
            iteration = 0
            
            while iteration < max_iterations:
                response = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=2000,
                    tools=tools,
                    messages=messages
                )
                
                # Check if we should stop
                if response.stop_reason == "end_turn":
                    break
                
                # Process tool uses if any
                tool_used = False
                for content_block in response.content:
                    if content_block.type == "tool_use":
                        tool_used = True
                        tool_name = content_block.name
                        tool_input = content_block.input
                        tool_use_id = content_block.id
                        
                        # Process the tool
                        tool_result = self._process_tool_call(tool_name, tool_input)
                        
                        # Add assistant response and tool result
                        messages.append({
                            "role": "assistant",
                            "content": response.content
                        })
                        
                        messages.append({
                            "role": "user",
                            "content": [{
                                "type": "tool_result",
                                "tool_use_id": tool_use_id,
                                "content": json.dumps(tool_result)
                            }]
                        })
                
                if not tool_used:
                    break
                
                iteration += 1
            
            # Extract final analysis
            final_text = ""
            for content_block in response.content:
                if hasattr(content_block, 'text'):
                    final_text = content_block.text
                    break
            
            return {
                'agent_analysis': final_text,
                'analysis_method': 'claude-agents',
                'iterations': iteration
            }
            
        except Exception as e:
            return {
                'error': f'Agent analysis failed: {str(e)}',
                'analysis_method': 'claude-agents'
            }
    
    def _extract_meta_description(self, soup):
        """Extract meta description"""
        meta = soup.find('meta', attrs={'name': 'description'})
        return meta.get('content', 'N/A') if meta else 'N/A'
