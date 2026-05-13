"""
AI Analyzer module using Claude to compare websites
"""
import json
from anthropic import Anthropic
from config import Config


class WebsiteAnalyzer:
    """Uses Claude AI to analyze and compare websites"""
    
    def __init__(self):
        self.client = Anthropic()
        self.conversation_history = []
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []
    
    def analyze_websites(self, user_website, competitor_website, scraper_mode='static'):
        """
        Analyze user's website vs competitor's website
        
        Args:
            user_website (dict): Scraped user website data
            competitor_website (dict): Scraped competitor website data
            scraper_mode (str): Type of scraper used ('claude-agents' or 'static')
            
        Returns:
            dict: Analysis results
        """
        self.reset_conversation()
        
        # Check for scraping errors
        if not user_website.get('success'):
            return {
                'success': False,
                'error': f"Could not analyze user website: {user_website.get('error')}"
            }
        
        if not competitor_website.get('success'):
            return {
                'success': False,
                'error': f"Could not analyze competitor website: {competitor_website.get('error')}"
            }
        
        try:
            # Handle both agent-based and static scraping
            if scraper_mode == 'claude-agents':
                analysis_prompt = self._create_agent_based_analysis_prompt(user_website, competitor_website)
            else:
                analysis_prompt = self._create_analysis_prompt(user_website, competitor_website)
            
            # First message to Claude
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                messages=[{
                    "role": "user",
                    "content": analysis_prompt
                }]
            )
            
            initial_analysis = response.content[0].text
            self.conversation_history.append({
                "role": "user",
                "content": analysis_prompt
            })
            self.conversation_history.append({
                "role": "assistant",
                "content": initial_analysis
            })
            
            # Follow-up questions for deeper insights
            follow_up_prompt = self._create_followup_prompt()
            
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1500,
                messages=self.conversation_history + [{
                    "role": "user",
                    "content": follow_up_prompt
                }]
            )
            
            followup_analysis = response.content[0].text
            self.conversation_history.append({
                "role": "user",
                "content": follow_up_prompt
            })
            self.conversation_history.append({
                "role": "assistant",
                "content": followup_analysis
            })
            
            # Get user and competitor URLs
            if scraper_mode == 'claude-agents':
                user_url = user_website.get('url', 'N/A')
                competitor_url = competitor_website.get('url', 'N/A')
            else:
                user_url = user_website.get('url', 'N/A')
                competitor_url = competitor_website.get('url', 'N/A')
            
            return {
                'success': True,
                'initial_analysis': initial_analysis,
                'detailed_insights': followup_analysis,
                'user_website_url': user_url,
                'competitor_website_url': competitor_url
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': f'Error during analysis: {str(e)}'
            }
    
    def _create_analysis_prompt(self, user_website, competitor_website):
        """Create initial analysis prompt for Claude"""
        
        prompt = f"""
You are an expert website analyst and UX/UI expert. I'm going to provide you with detailed information about two websites - one is the user's website and one is their competitor's website. Your job is to analyze both and provide a comprehensive comparison.

USER'S WEBSITE:
Title: {user_website.get('title', 'N/A')}
URL: {user_website.get('url', 'N/A')}
Meta Description: {user_website.get('meta_description', 'N/A')}
Navigation Menu: {', '.join(user_website.get('navigation', [])[:5]) or 'N/A'}
Headings H1: {', '.join(user_website.get('headings', {}).get('h1', [])[:3]) or 'N/A'}
Number of Images: {len(user_website.get('images', []))}
Number of Links: {len(user_website.get('links', {}).get('internal', [])) + len(user_website.get('links', {}).get('external', []))}
Features Mentioned: {len(user_website.get('features', []))}
Content Preview: {user_website.get('main_content', 'N/A')[:500]}

COMPETITOR'S WEBSITE:
Title: {competitor_website.get('title', 'N/A')}
URL: {competitor_website.get('url', 'N/A')}
Meta Description: {competitor_website.get('meta_description', 'N/A')}
Navigation Menu: {', '.join(competitor_website.get('navigation', [])[:5]) or 'N/A'}
Headings H1: {', '.join(competitor_website.get('headings', {}).get('h1', [])[:3]) or 'N/A'}
Number of Images: {len(competitor_website.get('images', []))}
Number of Links: {len(competitor_website.get('links', {}).get('internal', [])) + len(competitor_website.get('links', {}).get('external', []))}
Features Mentioned: {len(competitor_website.get('features', []))}
Content Preview: {competitor_website.get('main_content', 'N/A')[:500]}

Please provide:
1. A brief overview of both websites
2. What the USER'S website is doing WELL
3. What the COMPETITOR'S website is doing WELL
4. CRITICAL GAPS - What important elements are missing from the USER'S website compared to competitor
5. WHY the competitor might be getting more traction (based on what you see)
6. IMMEDIATE ACTIONABLE improvements the user should make

Be specific and practical in your recommendations.
"""
        return prompt
    
    def _create_followup_prompt(self):
        """Create follow-up prompt for deeper insights"""
        
        prompt = """
Based on your analysis above, please now provide:

1. CONTENT STRATEGY - What content gaps exist? What topics should the user cover?
2. TECHNICAL SEO - Based on what we see, any obvious technical issue areas?
3. USER EXPERIENCE REVIEW - How user-friendly does the user's site appear vs competitor?
4. CALL-TO-ACTION (CTA) STRENGTH - Does the user's site have clear CTAs? How does it compare?
5. CONVERSION OPTIMIZATION - What specific changes would most likely improve conversions?
6. PRIORITY ACTION PLAN - List top 3 things to implement immediately (in order of importance)

Be concise but thorough. These will be actionable items for the user to work on.
"""
        return prompt
    
    def _create_agent_based_analysis_prompt(self, user_website, competitor_website):
        """Create analysis prompt optimized for Agent-based scraping"""
        
        user_agent = user_website.get('agent_analysis', {})
        competitor_agent = competitor_website.get('agent_analysis', {})
        user_basic = user_website.get('basic_info', {})
        competitor_basic = competitor_website.get('basic_info', {})
        
        prompt = f"""
You are an expert business analyst and conversion strategist. I've used AI agents to intelligently analyze two websites. Here's what they discovered:

USER'S WEBSITE - {user_basic.get('url', 'N/A')}
Title: {user_basic.get('title', 'N/A')}
Description: {user_basic.get('meta_description', 'N/A')}
Agent Analysis: {user_agent.get('agent_analysis', 'N/A')[:1000]}

COMPETITOR'S WEBSITE - {competitor_basic.get('url', 'N/A')}
Title: {competitor_basic.get('title', 'N/A')}
Description: {competitor_basic.get('meta_description', 'N/A')}
Agent Analysis: {competitor_agent.get('agent_analysis', 'N/A')[:1000]}

Based on this AI-extracted business intelligence, provide:

1. BUSINESS VALUE COMPARISON - Which site articulates value better? Why?
2. CONVERSION FUNNEL STRENGTH - Which has better conversion infrastructure?
3. CRITICAL BUSINESS GAPS - What is the user missing from a business perspective?
4. COMPETITIVE DISADVANTAGES - Why might competitors win customers?
5. TRUST & CREDIBILITY - Which site appears more trustworthy?
6. IMMEDIATE PRIORITIES - What 5 things should user implement first?

Focus on business impact, not technical details.
"""
        return prompt
    
    def get_quick_summary(self, user_website, competitor_website):
        """Get a quick 1-2 sentence summary comparison"""
        
        if not user_website.get('success') or not competitor_website.get('success'):
            return "Unable to compare websites due to scraping errors"
        
        user_strength = len(user_website.get('features', []))
        competitor_strength = len(competitor_website.get('features', []))
        
        user_links = len(user_website.get('links', {}).get('internal', []))
        competitor_links = len(competitor_website.get('links', {}).get('internal', []))
        
        summary = f"User site has {user_strength} listed features vs competitor's {competitor_strength}. "
        summary += f"User site has {user_links} internal links vs competitor's {competitor_links}. "
        
        if competitor_strength > user_strength or competitor_links > user_links:
            summary += "The competitor appears to have more comprehensive content and navigation."
        else:
            summary += "The user's site appears to have comparable or better structure."
        
        return summary
