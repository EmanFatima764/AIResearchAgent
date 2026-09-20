"""
Research Agent Class
Handles web search and report generation using Groq LLM
"""

from groq import Groq
from search_utils import DuckDuckGoSearch
from typing import List, Dict, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ResearchAgent:
    """
    An AI agent that researches topics and generates comprehensive reports.
    """
    
    def __init__(
        self,
        groq_api_key: str,
        model_name: str = "mixtral-8x7b-32768",
        temperature: float = 0.7,
        max_tokens: int = 2000
    ):
        """
        Initialize the Research Agent.
        
        Args:
            groq_api_key: API key for Groq
            model_name: LLM model to use
            temperature: Creativity level (0-2)
            max_tokens: Maximum tokens for generation
        """
        self.client = Groq(api_key=groq_api_key)
        self.model_name = model_name
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.search_engine = DuckDuckGoSearch()
        
        logger.info(f"Research Agent initialized with model: {model_name}")
    
    def search(self, query: str, num_results: int = 5) -> List[Dict]:
        """
        Search for information about a topic.
        
        Args:
            query: Search query/topic
            num_results: Number of results to fetch
            
        Returns:
            List of search results with title, link, and snippet
        """
        logger.info(f"Searching for: {query}")
        results = self.search_engine.search(query, num_results=num_results)
        logger.info(f"Found {len(results)} results")
        return results
    
    def generate_report(
        self,
        topic: str,
        search_results: List[Dict],
        report_style: str = "comprehensive"
    ) -> str:
        """
        Generate a research report based on search results.
        
        Args:
            topic: Research topic
            search_results: List of search results
            report_style: Style of report (comprehensive, brief, academic)
            
        Returns:
            Generated report as a string
        """
        # Prepare context from search results
        context = self._prepare_context(search_results)
        
        # Create prompt based on report style
        prompt = self._create_prompt(topic, context, report_style)
        
        logger.info(f"Generating {report_style} report for: {topic}")
        
        try:
            message = self.client.messages.create(
                model=self.model_name,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            report = message.content[0].text
            logger.info("Report generated successfully")
            return report
            
        except Exception as e:
            logger.error(f"Error generating report: {str(e)}")
            raise
    
    def _prepare_context(self, search_results: List[Dict]) -> str:
        """
        Prepare context string from search results.
        
        Args:
            search_results: List of search results
            
        Returns:
            Formatted context string
        """
        context = "# Research Context\n\n"
        
        for i, result in enumerate(search_results, 1):
            title = result.get('title', 'Unknown')
            snippet = result.get('snippet', 'No snippet available')
            url = result.get('link', 'N/A')
            
            context += f"## Source {i}: {title}\n"
            context += f"**URL**: {url}\n"
            context += f"**Summary**: {snippet}\n\n"
        
        return context
    
    def _create_prompt(
        self,
        topic: str,
        context: str,
        report_style: str
    ) -> str:
        """
        Create a prompt for report generation.
        
        Args:
            topic: Research topic
            context: Context from search results
            report_style: Style of report to generate
            
        Returns:
            Formatted prompt for the LLM
        """
        style_instructions = {
            "comprehensive": """
            Write a comprehensive and well-structured report that includes:
            1. Executive Summary - Brief overview of key findings
            2. Introduction - Context and relevance of the topic
            3. Main Sections - Detailed analysis organized by subtopics
            4. Key Findings - Most important discoveries
            5. Implications - Significance and potential impact
            6. Conclusion - Summary of insights
            7. Future Outlook - Emerging trends or future considerations
            
            Use clear headings, bullet points, and markdown formatting.
            """,
            "brief": """
            Write a concise 3-5 paragraph summary including:
            1. What is this about?
            2. Key facts and findings
            3. Why does it matter?
            4. What's next?
            
            Keep it short and to the point.
            """,
            "academic": """
            Write an academic-style research paper including:
            1. Abstract - 100-150 words
            2. Introduction - Background and research question
            3. Literature Review - Current state of knowledge
            4. Findings - Key discoveries from recent research
            5. Analysis - Critical evaluation
            6. References - Sources used
            
            Use formal language and academic structure.
            """
        }
        
        instructions = style_instructions.get(report_style, style_instructions["comprehensive"])
        
        prompt = f"""
You are an expert research analyst. Your task is to write a detailed research report about the following topic:

**Topic**: {topic}

{instructions}

Here's the research context you should use as a foundation:

{context}

Please generate a high-quality, informative, and well-organized report based on this information.
Provide original analysis and synthesis of the information, not just a summary.
Make sure the report is accurate, engaging, and addresses the topic comprehensively.
"""
        
        return prompt
    
    def generate_quick_summary(self, topic: str) -> str:
        """
        Generate a quick summary without detailed research.
        
        Args:
            topic: Topic to summarize
            
        Returns:
            Quick summary text
        """
        prompt = f"""
Provide a quick, concise summary (2-3 paragraphs) about: {topic}

Focus on:
- What it is
- Why it matters
- Key recent developments
"""
        
        try:
            message = self.client.messages.create(
                model=self.model_name,
                max_tokens=500,
                temperature=self.temperature,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return message.content[0].text
            
        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            raise
    
    def add_follow_up_research(
        self,
        initial_topic: str,
        follow_up_question: str,
        initial_report: str
    ) -> str:
        """
        Generate follow-up research based on initial report.
        
        Args:
            initial_topic: Original research topic
            follow_up_question: Additional question
            initial_report: The initial research report
            
        Returns:
            Follow-up research as a string
        """
        search_results = self.search(follow_up_question, num_results=3)
        context = self._prepare_context(search_results)
        
        prompt = f"""
Based on the following research report about "{initial_topic}":

{initial_report}

---

Please provide detailed follow-up research answering this question: {follow_up_question}

Use the following additional sources:

{context}

Provide a comprehensive answer that builds on the initial report.
"""
        
        try:
            message = self.client.messages.create(
                model=self.model_name,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return message.content[0].text
            
        except Exception as e:
            logger.error(f"Error generating follow-up research: {str(e)}")
            raise
