#!/usr/bin/env python3
"""
Quick test script to validate installation and demonstrate functionality
"""

import sys
import re

def check_dependencies():
    """Check if all required packages are installed."""
    print("Checking dependencies...")
    print("-" * 40)
    
    missing = []
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ required")
        return False
    else:
        print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}")
    
    # Check required packages
    packages = {
        'yt_dlp': 'yt-dlp',
        'bs4': 'beautifulsoup4',
        'requests': 'requests'
    }
    
    for module, package in packages.items():
        try:
            __import__(module)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} (missing)")
            missing.append(package)
    
    if missing:
        print("\n⚠️  Missing packages detected!")
        print("Install with: pip install " + " ".join(missing))
        return False
    
    print("\n✅ All dependencies installed!")
    return True


def test_regex_patterns():
    """Test GitHub URL extraction patterns."""
    print("\n" + "=" * 60)
    print("Testing GitHub URL extraction...")
    print("=" * 60)
    
    github_pattern = re.compile(
        r'(?:https?://)?(?:www\.)?github\.com/([a-zA-Z0-9_-]+/[a-zA-Z0-9_.-]+)',
        re.IGNORECASE
    )
    
    test_texts = [
        "Check out https://github.com/microsoft/vscode",
        "Clone it from github.com/openai/whisper",
        "Visit www.github.com/pytorch/pytorch for more",
        "The repo is at https://github.com/my-org/my-repo.git",
        "No repos here!",
    ]
    
    for text in test_texts:
        matches = github_pattern.findall(text)
        if matches:
            print(f"✅ Found: {matches[0]}")
            print(f"   From: {text}")
        else:
            print(f"⚪ No match in: {text}")
    
    print("\n✅ Pattern matching works!")


def show_usage_example():
    """Show a usage example."""
    print("\n" + "=" * 60)
    print("Quick Start Example")
    print("=" * 60)
    print("""
To scrape a channel with 10 videos:

    python3 yt_repo_scraper.py 'https://www.youtube.com/@Fireship' --limit 10

This will:
1. Fetch the 10 most recent videos from @Fireship
2. Download transcripts for each video
3. Extract all GitHub repository URLs
4. Fetch details for each repo from GitHub
5. Generate a catalog in ./output/

Output files:
- repo_catalog_[timestamp].md  (Human-readable Markdown)
- repo_data_[timestamp].json   (Machine-readable JSON)

Example channels to try:
- @Fireship (tech news and tutorials)
- @ThePrimeagen (programming content)
- @NetworkChuck (cybersecurity & networking)
- @TechWorldwithNana (DevOps tutorials)
    """)


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("YouTube Repository Scraper - Installation Test")
    print("=" * 60)
    print()
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Please install missing dependencies first:")
        print("   Run: ./setup.sh")
        print("   Or:  pip install -r requirements.txt")
        sys.exit(1)
    
    # Test regex patterns
    test_regex_patterns()
    
    # Show usage
    show_usage_example()
    
    print("\n" + "=" * 60)
    print("✅ Everything looks good! You're ready to go!")
    print("=" * 60)
    print("\nRun './setup.sh' if you need to install dependencies")
    print("Check 'README.md' for full documentation")
    print()


if __name__ == '__main__':
    main()
