"""
OpenAI-Powered Website Comparison Analyzer
Provides detailed business-perspective analysis using GPT-4
"""
from openai import OpenAI
from config import Config


class OpenAIAnalyzer:
    """Uses OpenAI GPT to analyze and compare websites"""
    
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.model = "gpt-4o"
        self.conversation_history = []
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []
    
    def analyze_websites_comprehensive(self, user_website, competitor_website):
        """
        Comprehensive business analysis comparing two websites
        
        Args:
            user_website (dict): Scraped user website data
            competitor_website (dict): Scraped competitor website data
            
        Returns:
            dict: Complete business analysis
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
            # Step 1: Initial comprehensive analysis
            print("  Running comprehensive analysis...")
            initial_analysis = self._get_comprehensive_analysis(user_website, competitor_website)
            
            # Step 2: Detailed business comparison
            print("  Analyzing competitive positioning...")
            business_comparison = self._get_business_comparison(initial_analysis, user_website, competitor_website)
            
            # Step 3: Strategic recommendations
            print("  Generating strategic recommendations...")
            recommendations = self._get_strategic_recommendations(initial_analysis, business_comparison)
            
            # Step 4: Gap analysis
            print("  Performing gap analysis...")
            gap_analysis = self._get_gap_analysis(initial_analysis, business_comparison)
            
            return {
                'success': True,
                'user_website_url': user_website.get('url', 'N/A'),
                'competitor_website_url': competitor_website.get('url', 'N/A'),
                'comprehensive_analysis': initial_analysis,
                'business_comparison': business_comparison,
                'strategic_recommendations': recommendations,
                'gap_analysis': gap_analysis,
                'scraper_mode': 'openai-gpt',
                'model_used': self.model
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': f'Error during analysis: {str(e)}'
            }
    
    def _get_comprehensive_analysis(self, user_website, competitor_website):
        """Get comprehensive analysis of both websites"""
        
        user_gpt = user_website.get('gpt_analysis', {})
        competitor_gpt = competitor_website.get('gpt_analysis', {})
        user_basic = user_website.get('basic_data', {})
        competitor_basic = competitor_website.get('basic_data', {})
        
        prompt = f"""
COMPREHENSIVE WEBSITE COMPARISON ANALYSIS

USER'S WEBSITE: {user_basic.get('url', 'N/A')}
- Title: {user_basic.get('title', 'N/A')}
- Description: {user_basic.get('meta_description', 'N/A')}
- AI Analysis: {user_gpt.get('analysis', 'N/A')[:1000]}

COMPETITOR'S WEBSITE: {competitor_basic.get('url', 'N/A')}
- Title: {competitor_basic.get('title', 'N/A')}
- Description: {competitor_basic.get('meta_description', 'N/A')}
- AI Analysis: {competitor_gpt.get('analysis', 'N/A')[:1000]}

PROVIDE COMPREHENSIVE ANALYSIS:

1. VALUE PROPOSITION COMPARISON
   - User's value statement vs Competitor's
   - Which is clearer and more compelling?
   - Differentiation level

2. MARKET POSITIONING
   - Where does user fit in market?
   - Where does competitor fit?
   - Competitive landscape

3. AUDIENCE & MESSAGING
   - User's target audience clarity
   - Competitor's audience targeting
   - Message resonance

4. STRENGTHS & WEAKNESSES
   User Strengths:
   - List 3-5 key strengths
   User Weaknesses:
   - List 3-5 weaknesses
   Competitor Strengths:
   - List 3-5 strengths
   Competitor Weaknesses:
   - List 3-5 weaknesses

5. CONVERSION CAPABILITY
   - User's conversion setup rating (1-10)
   - Competitor's conversion setup (1-10)
   - Key difference explanation

6. TRUST & CREDIBILITY
   - User's trust indicators
   - Competitor's trust indicators
   - Who appears more trustworthy?

Format as clear, business-focused analysis. Use data observed.
"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
    
    def _get_business_comparison(self, initial_analysis, user_website, competitor_website):
        """Get detailed business-perspective comparison"""
        
        prompt = f"""
Based on this analysis:

{initial_analysis}

Provide BUSINESS-FOCUSED comparison addressing:

1. MARKET OPPORTUNITY
   - What market opportunity can user capture that competitor is missing?
   - How big is this opportunity?

2. CUSTOMER JOURNEY
   - User's customer journey: Clear? Complete?
   - Competitor's customer journey: Strengths?
   - Which has better journey design?

3. PRICING & REVENUE
   - Is pricing transparent? (User vs Competitor)
   - Revenue model clarity?
   - Which approach is more effective?

4. CONTENT & EDUCATION
   - Educational content presence? (Both sites)
   - Blog/resource strategy?
   - Which provides more value?

5. SOCIAL PROOF
   - Testimonials, reviews, case studies presence?
   - Which has stronger social proof?
   - Impact on buying decision?

6. SEO & VISIBILITY
   - Keyword strategy indicators
   - Content optimization level
   - Likely search visibility comparison

7. MOBILE & ACCESSIBILITY
   - Mobile-first design indicators?
   - Accessibility features?
   - User experience on different devices

Format as executive summary with specific observations.
"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
    
    def _get_strategic_recommendations(self, initial_analysis, business_comparison):
        """Get strategic recommendations"""
        
        prompt = f"""
Based on this comprehensive analysis:

INITIAL ANALYSIS:
{initial_analysis}

BUSINESS COMPARISON:
{business_comparison}

Provide STRATEGIC RECOMMENDATIONS for the user to compete better:

1. IMMEDIATE ACTIONS (0-30 days)
   - Top 3-5 quick wins
   - High impact, low effort
   - Clear implementation steps

2. SHORT-TERM STRATEGY (1-3 months)
   - Content & positioning improvements
   - User experience enhancements
   - Lead generation optimization

3. MEDIUM-TERM STRATEGY (3-6 months)
   - Market positioning shift
   - New offering/service development
   - Partnership opportunities
   - Brand building initiatives

4. LONG-TERM POSITIONING (6-12 months)
   - Market leadership positioning
   - Competitive differentiation
   - Category creation potential
   - Revenue scaling strategies

5. RESOURCE ALLOCATION
   - Where to invest development resources?
   - Marketing budget priorities?
   - Team skill gaps to address?

6. METRICS TO TRACK
   - KPIs to implement
   - Benchmarks vs competitor
   - Success indicators

Format as actionable strategy with specific tactics.
"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
    
    def _get_gap_analysis(self, initial_analysis, business_comparison):
        """Get detailed gap analysis"""
        
        prompt = f"""
Based on this analysis:

{initial_analysis}

{business_comparison}

PROVIDE CRITICAL GAP ANALYSIS:

Format your response as a table/list with:

FEATURE/ELEMENT | USER HAS | COMPETITOR HAS | IMPACT | PRIORITY

Examples of features to analyze:
- Pricing page
- Contact forms
- Testimonials/reviews
- Case studies
- Blog/resources
- Video content
- Security badges
- Trust signals
- CTAs on pages
- Lead magnets
- Product demos
- FAQ section
- Live chat/support
- Mobile optimization
- Social proof
- Team/About page
- Company history
- Integration partners
- Industry certifications

For each gap:
1. Why is it important?
2. How does competitor exploit this gap?
3. How quickly can user close it?
4. Expected business impact if closed?

End with:
TOP 5 CRITICAL GAPS TO CLOSE:
1. [Gap] - [Why important] - [Timeline]
2. [Gap] - [Why important] - [Timeline]
... etc
"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
