"""
Search Utilities
Provides web search functionality using DuckDuckGo API
"""

from duckduckgo_search import DDGS
from typing import List, Dict, Optional
import logging
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DuckDuckGoSearch:
    """
    Search engine using DuckDuckGo API
    Free to use, no API key required
    """
    
    def __init__(self, timeout: int = 10, region: str = "en-us"):
        """
        Initialize DuckDuckGo search engine.
        
        Args:
            timeout: Request timeout in seconds
            region: Region/locale for search results
        """
        self.ddgs = DDGS(timeout=timeout)
        self.region = region
        self.logger = logger
        
    def search(
        self,
        query: str,
        num_results: int = 5,
        safe_search: bool = True
    ) -> List[Dict]:
        """
        Perform a web search using DuckDuckGo.
        
        Args:
            query: Search query
            num_results: Number of results to return (max 30)
            safe_search: Enable safe search filter
            
        Returns:
            List of search results with title, link, and snippet
        """
        if not query or not query.strip():
            logger.warning("Empty search query provided")
            return []
        
        try:
            self.logger.info(f"Searching for: {query}")
            
            # Perform search
            results = []
            try:
                search_results = self.ddgs.text(
                    query,
                    max_results=num_results,
                    region=self.region,
                    safesearch="On" if safe_search else "Off"
                )
                
                # Format results
                for result in search_results:
                    formatted_result = {
                        'title': result.get('title', 'Unknown Title'),
                        'link': result.get('href', result.get('link', 'N/A')),
                        'snippet': result.get('body', 'No snippet available')
                    }
                    results.append(formatted_result)
                    
            except Exception as e:
                self.logger.error(f"DuckDuckGo search error: {str(e)}")
                raise
            
            self.logger.info(f"Retrieved {len(results)} results")
            return results
            
        except Exception as e:
            self.logger.error(f"Search failed: {str(e)}")
            raise
    
    def search_news(
        self,
        query: str,
        num_results: int = 5,
        timelimit: Optional[str] = None
    ) -> List[Dict]:
        """
        Search for news articles.
        
        Args:
            query: Search query
            num_results: Number of results
            timelimit: Time limit (d/w/m for day/week/month)
            
        Returns:
            List of news results
        """
        try:
            self.logger.info(f"Searching news for: {query}")
            
            results = []
            search_results = self.ddgs.news(
                query,
                max_results=num_results,
                timelimit=timelimit
            )
            
            for result in search_results:
                formatted_result = {
                    'title': result.get('title', 'Unknown Title'),
                    'link': result.get('url', 'N/A'),
                    'snippet': result.get('body', 'No snippet available'),
                    'source': result.get('source', 'Unknown Source'),
                    'date': result.get('date', 'Unknown Date')
                }
                results.append(formatted_result)
            
            self.logger.info(f"Retrieved {len(results)} news articles")
            return results
            
        except Exception as e:
            self.logger.error(f"News search failed: {str(e)}")
            raise
    
    def search_images(
        self,
        query: str,
        num_results: int = 5
    ) -> List[Dict]:
        """
        Search for images.
        
        Args:
            query: Search query
            num_results: Number of images to return
            
        Returns:
            List of image results
        """
        try:
            self.logger.info(f"Searching images for: {query}")
            
            results = []
            search_results = self.ddgs.images(
                query,
                max_results=num_results
            )
            
            for result in search_results:
                formatted_result = {
                    'title': result.get('title', 'Unknown'),
                    'image_url': result.get('image', 'N/A'),
                    'source_url': result.get('url', 'N/A')
                }
                results.append(formatted_result)
            
            self.logger.info(f"Retrieved {len(results)} images")
            return results
            
        except Exception as e:
            self.logger.error(f"Image search failed: {str(e)}")
            raise
    
    def batch_search(
        self,
        queries: List[str],
        num_results: int = 3
    ) -> Dict[str, List[Dict]]:
        """
        Perform multiple searches.
        
        Args:
            queries: List of search queries
            num_results: Results per query
            
        Returns:
            Dictionary with query as key and results as value
        """
        all_results = {}
        
        for query in queries:
            try:
                results = self.search(query, num_results=num_results)
                all_results[query] = results
                time.sleep(1)  # Rate limiting
            except Exception as e:
                self.logger.error(f"Batch search failed for '{query}': {str(e)}")
                all_results[query] = []
        
        return all_results


class SearchResult:
    """Data class for search results"""
    
    def __init__(self, title: str, link: str, snippet: str, source: str = "web"):
        self.title = title
        self.link = link
        self.snippet = snippet
        self.source = source
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            'title': self.title,
            'link': self.link,
            'snippet': self.snippet,
            'source': self.source
        }
    
    def to_markdown(self) -> str:
        """Format as markdown"""
        return f"**{self.title}**\n{self.snippet}\n[Read more]({self.link})\n"


def merge_search_results(
    results_list: List[List[Dict]],
    remove_duplicates: bool = True
) -> List[Dict]:
    """
    Merge multiple search result lists.
    
    Args:
        results_list: List of result lists
        remove_duplicates: Remove duplicate results
        
    Returns:
        Merged results list
    """
    merged = []
    seen_links = set()
    
    for results in results_list:
        for result in results:
            link = result.get('link', '')
            if remove_duplicates:
                if link not in seen_links:
                    merged.append(result)
                    seen_links.add(link)
            else:
                merged.append(result)
    
    return merged
