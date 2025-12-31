#!/usr/bin/env python3
"""
Example script showing how to use the scraper programmatically
"""

from pathlib import Path
from yt_repo_scraper import GitHubRepoExtractor

def example_basic():
    """Basic example: Scrape a channel with default settings"""
    print("Example 1: Basic usage")
    print("-" * 40)
    
    # Create extractor
    extractor = GitHubRepoExtractor(output_dir="./examples/basic_output")
    
    # Process channel (limit to 5 videos for testing)
    channel_url = "https://www.youtube.com/@Fireship"
    extractor.process_channel(channel_url, video_limit=5)


def example_custom():
    """Custom example: More control over the process"""
    print("\nExample 2: Custom processing")
    print("-" * 40)
    
    extractor = GitHubRepoExtractor(output_dir="./examples/custom_output")
    
    # You could also manually call individual methods:
    # videos = extractor.get_channel_videos(channel_url, limit=10)
    # for video in videos:
    #     transcript = extractor.get_video_transcript(video['url'])
    #     repos = extractor.extract_github_repos(transcript)
    #     # Process repos...


def example_analyze_catalog():
    """Example: Read and analyze generated catalog data"""
    import json
    from pathlib import Path
    
    print("\nExample 3: Analyzing catalog data")
    print("-" * 40)
    
    # Find the most recent JSON catalog
    output_dir = Path("./output")
    
    if not output_dir.exists():
        print("No output directory found. Run the scraper first!")
        return
    
    json_files = list(output_dir.glob("repo_data_*.json"))
    
    if not json_files:
        print("No catalog data found. Run the scraper first!")
        return
    
    # Load most recent catalog
    latest_catalog = max(json_files, key=lambda p: p.stat().st_mtime)
    
    with open(latest_catalog, 'r') as f:
        data = json.load(f)
    
    print(f"\nAnalyzing: {latest_catalog.name}")
    print(f"Total repositories: {data['total_repos']}")
    
    # Find most starred repos
    repos = data['repositories']
    sorted_repos = sorted(
        repos.items(),
        key=lambda x: x[1]['stars'],
        reverse=True
    )
    
    print("\nTop 5 most starred repositories:")
    for repo_name, info in sorted_repos[:5]:
        print(f"  ⭐ {info['stars']:,} - {repo_name}")
        print(f"     {info['description'][:80]}...")
    
    # Language distribution
    languages = {}
    for repo_name, info in repos.items():
        lang = info['language'] or 'Unknown'
        languages[lang] = languages.get(lang, 0) + 1
    
    print("\nLanguage distribution:")
    for lang, count in sorted(languages.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"  {lang}: {count} repos")


if __name__ == '__main__':
    # Run examples
    # Uncomment the example you want to run:
    
    # example_basic()
    # example_custom()
    example_analyze_catalog()
    
    print("\n✅ Examples complete!")
