"""
Advanced Usage Examples for AI Research Agent
Demonstrates various ways to use the research agent programmatically
"""

from research_agent import ResearchAgent
from search_utils import DuckDuckGoSearch
from config import GROQ_API_KEY, MODEL_NAME
import json


def example_1_basic_research():
    """Example 1: Basic research and report generation"""
    print("=" * 60)
    print("Example 1: Basic Research Report")
    print("=" * 60)
    
    agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME
    )
    
    topic = "Impact of AI on Healthcare"
    
    # Search
    print(f"\nSearching for: {topic}")
    results = agent.search(topic, num_results=5)
    
    print(f"Found {len(results)} sources:")
    for i, result in enumerate(results, 1):
        print(f"  {i}. {result['title']}")
    
    # Generate report
    print("\nGenerating comprehensive report...")
    report = agent.generate_report(topic, results)
    
    print("\n" + report)
    
    # Save to file
    with open("report_healthcare_ai.txt", "w") as f:
        f.write(report)
    print("\n✅ Report saved to: report_healthcare_ai.txt")


def example_2_multiple_report_styles():
    """Example 2: Generate same topic in different styles"""
    print("\n" + "=" * 60)
    print("Example 2: Multiple Report Styles")
    print("=" * 60)
    
    agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME
    )
    
    topic = "Quantum Computing Advances"
    results = agent.search(topic, num_results=5)
    
    styles = ["comprehensive", "brief", "academic"]
    
    for style in styles:
        print(f"\nGenerating {style} report...")
        report = agent.generate_report(topic, results, report_style=style)
        
        filename = f"report_{style}.txt"
        with open(filename, "w") as f:
            f.write(report)
        print(f"✅ Saved to: {filename}")


def example_3_quick_summary():
    """Example 3: Generate quick summary without detailed research"""
    print("\n" + "=" * 60)
    print("Example 3: Quick Summary")
    print("=" * 60)
    
    agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME,
        max_tokens=500
    )
    
    topic = "Latest Developments in Renewable Energy"
    
    print(f"\nGenerating quick summary for: {topic}")
    summary = agent.generate_quick_summary(topic)
    
    print("\n" + summary)


def example_4_follow_up_research():
    """Example 4: Generate follow-up research based on initial report"""
    print("\n" + "=" * 60)
    print("Example 4: Follow-up Research")
    print("=" * 60)
    
    agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME
    )
    
    initial_topic = "Climate Change Solutions"
    follow_up_question = "What are the economic impacts of implementing these solutions?"
    
    # Get initial report (simulated here)
    results = agent.search(initial_topic, num_results=3)
    initial_report = agent.generate_report(initial_topic, results)
    
    print(f"Initial topic: {initial_topic}")
    print(f"Follow-up question: {follow_up_question}")
    
    # Generate follow-up research
    print("\nGenerating follow-up research...")
    follow_up = agent.add_follow_up_research(
        initial_topic=initial_topic,
        follow_up_question=follow_up_question,
        initial_report=initial_report
    )
    
    print("\n" + follow_up)
    
    with open("follow_up_research.txt", "w") as f:
        f.write(follow_up)
    print("\n✅ Follow-up research saved to: follow_up_research.txt")


def example_5_news_research():
    """Example 5: Research using news articles"""
    print("\n" + "=" * 60)
    print("Example 5: News-Based Research")
    print("=" * 60)
    
    search = DuckDuckGoSearch()
    
    topic = "AI Breakthroughs"
    
    print(f"\nSearching news for: {topic}")
    news_results = search.search_news(topic, num_results=5, timelimit="w")
    
    print(f"Found {len(news_results)} recent news articles:\n")
    for i, news in enumerate(news_results, 1):
        print(f"{i}. {news['title']}")
        print(f"   Source: {news.get('source', 'Unknown')}")
        print(f"   Date: {news.get('date', 'Unknown')}")
        print(f"   URL: {news['link']}\n")


def example_6_batch_research():
    """Example 6: Research multiple topics"""
    print("\n" + "=" * 60)
    print("Example 6: Batch Research Multiple Topics")
    print("=" * 60)
    
    search = DuckDuckGoSearch()
    
    topics = [
        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing"
    ]
    
    print(f"Researching {len(topics)} topics...")
    results = search.batch_search(topics, num_results=3)
    
    # Save results
    with open("batch_research_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    for topic, topic_results in results.items():
        print(f"\n{topic}: {len(topic_results)} results found")


def example_7_custom_configuration():
    """Example 7: Use custom configuration for different scenarios"""
    print("\n" + "=" * 60)
    print("Example 7: Custom Configuration")
    print("=" * 60)
    
    # Creative writing scenario
    print("\n1. Creative Research (high temperature, more creative)")
    creative_agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME,
        temperature=1.5,  # More creative
        max_tokens=2500
    )
    
    # Scientific research scenario
    print("\n2. Scientific Research (low temperature, more focused)")
    scientific_agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME,
        temperature=0.3,  # More focused
        max_tokens=2000
    )
    
    # Quick research scenario
    print("\n3. Quick Research (fewer results, faster)")
    quick_agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name="gemma-7b-it",  # Faster model
        temperature=0.5,
        max_tokens=1000
    )
    
    print("\n✅ All agent configurations created successfully")


def example_8_error_handling():
    """Example 8: Proper error handling"""
    print("\n" + "=" * 60)
    print("Example 8: Error Handling")
    print("=" * 60)
    
    agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME
    )
    
    # Test with empty query
    try:
        print("\nTesting with empty query...")
        results = agent.search("", num_results=5)
        if not results:
            print("⚠️ No results for empty query")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
    
    # Test with valid query
    try:
        print("\nTesting with valid query...")
        results = agent.search("Python Programming", num_results=3)
        print(f"✅ Got {len(results)} results")
    except Exception as e:
        print(f"❌ Error: {str(e)}")


def example_9_save_and_load_results():
    """Example 9: Save and load research results"""
    print("\n" + "=" * 60)
    print("Example 9: Save and Load Results")
    print("=" * 60)
    
    agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME
    )
    
    topic = "Blockchain Technology"
    
    print(f"\nResearching: {topic}")
    results = agent.search(topic, num_results=5)
    
    # Save search results
    with open("search_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("✅ Search results saved to: search_results.json")
    
    # Load and use results
    print("\nLoading and processing results...")
    with open("search_results.json", "r") as f:
        loaded_results = json.load(f)
    
    print(f"Loaded {len(loaded_results)} results")
    
    # Generate report from loaded results
    report = agent.generate_report(topic, loaded_results)
    
    with open("report_from_saved_results.txt", "w") as f:
        f.write(report)
    
    print("✅ Report generated from loaded results")


def example_10_research_pipeline():
    """Example 10: Complete research pipeline"""
    print("\n" + "=" * 60)
    print("Example 10: Complete Research Pipeline")
    print("=" * 60)
    
    agent = ResearchAgent(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME,
        temperature=0.7,
        max_tokens=2000
    )
    
    # Define research parameters
    primary_topic = "Future of Work"
    subtopics = [
        "Remote Work Trends",
        "AI in Workplace",
        "Skills Development"
    ]
    
    print(f"Main Topic: {primary_topic}")
    print(f"Subtopics: {', '.join(subtopics)}")
    
    # Collect all results
    all_results = []
    all_reports = {}
    
    print("\n" + "-" * 40)
    for subtopic in subtopics:
        print(f"\nResearching: {subtopic}")
        results = agent.search(subtopic, num_results=3)
        all_results.extend(results)
        
        report = agent.generate_report(subtopic, results, report_style="brief")
        all_reports[subtopic] = report
    
    # Create comprehensive report
    print("\n" + "-" * 40)
    print("\nGenerating comprehensive report...")
    comprehensive_report = agent.generate_report(
        primary_topic,
        all_results,
        report_style="comprehensive"
    )
    
    # Save all reports
    with open("research_pipeline_results.txt", "w") as f:
        f.write("=" * 60 + "\n")
        f.write(f"RESEARCH PIPELINE: {primary_topic}\n")
        f.write("=" * 60 + "\n\n")
        
        for subtopic, report in all_reports.items():
            f.write(f"\n{'=' * 60}\n")
            f.write(f"SUBTOPIC: {subtopic}\n")
            f.write("=" * 60 + "\n")
            f.write(report)
            f.write("\n\n")
        
        f.write(f"\n{'=' * 60}\n")
        f.write(f"COMPREHENSIVE REPORT: {primary_topic}\n")
        f.write("=" * 60 + "\n")
        f.write(comprehensive_report)
    
    print("✅ Pipeline complete. Results saved to: research_pipeline_results.txt")


# Run examples
if __name__ == "__main__":
    print("\n🚀 AI Research Agent - Advanced Examples\n")
    
    examples = {
        "1": ("Basic Research", example_1_basic_research),
        "2": ("Multiple Report Styles", example_2_multiple_report_styles),
        "3": ("Quick Summary", example_3_quick_summary),
        "4": ("Follow-up Research", example_4_follow_up_research),
        "5": ("News Research", example_5_news_research),
        "6": ("Batch Research", example_6_batch_research),
        "7": ("Custom Configuration", example_7_custom_configuration),
        "8": ("Error Handling", example_8_error_handling),
        "9": ("Save/Load Results", example_9_save_and_load_results),
        "10": ("Research Pipeline", example_10_research_pipeline),
    }
    
    print("Available Examples:")
    for key, (name, _) in examples.items():
        print(f"  {key}. {name}")
    print("  0. Run All Examples")
    print("  q. Quit")
    
    choice = input("\nSelect an example (0-10, or q): ").strip().lower()
    
    if choice == "0":
        print("\nRunning all examples...\n")
        for _, (_, func) in sorted(examples.items()):
            try:
                func()
            except Exception as e:
                print(f"❌ Example failed: {str(e)}\n")
    elif choice == "q":
        print("Goodbye!")
    elif choice in examples:
        try:
            examples[choice][1]()
        except Exception as e:
            print(f"❌ Example failed: {str(e)}")
    else:
        print("❌ Invalid choice")
