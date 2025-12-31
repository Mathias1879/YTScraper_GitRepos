#!/bin/bash
# Quick start script for YouTube Repository Scraper

echo "=================================="
echo "YouTube Repository Scraper Setup"
echo "=================================="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip first."
    exit 1
fi

echo "✅ pip3 found"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "=================================="
    echo "Usage Examples:"
    echo "=================================="
    echo ""
    echo "1. Scrape a channel (10 most recent videos):"
    echo "   python3 yt_repo_scraper.py 'https://www.youtube.com/@Fireship' --limit 10"
    echo ""
    echo "2. Scrape all videos from a channel:"
    echo "   python3 yt_repo_scraper.py 'https://www.youtube.com/@channelname'"
    echo ""
    echo "3. Custom output directory:"
    echo "   python3 yt_repo_scraper.py 'https://www.youtube.com/@channelname' --output ./my_repos"
    echo ""
    echo "=================================="
    echo ""
    echo "📄 Check README.md for more information!"
    echo ""
else
    echo ""
    echo "❌ Installation failed. Please check the errors above."
    exit 1
fi
