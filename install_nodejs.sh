#!/bin/bash
# Install Node.js using Homebrew (for macOS)

echo "=================================="
echo "Installing Node.js for yt-dlp"
echo "=================================="
echo ""

# Check if Homebrew is installed
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew is not installed."
    echo ""
    echo "Install Homebrew first:"
    echo '/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
    exit 1
fi

echo "✅ Homebrew found"
echo ""

# Check if Node.js is already installed
if command -v node &> /dev/null; then
    echo "✅ Node.js is already installed: $(node --version)"
    echo ""
else
    echo "📦 Installing Node.js..."
    brew install node
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Node.js installed successfully: $(node --version)"
        echo "✅ npm installed: $(npm --version)"
    else
        echo ""
        echo "❌ Installation failed. Please check the errors above."
        exit 1
    fi
fi

echo ""
echo "=================================="
echo "✅ Setup Complete!"
echo "=================================="
echo ""
echo "You can now run the scraper with full transcript support:"
echo "python3 yt_repo_scraper.py 'https://www.youtube.com/@channelname' --limit 10"
echo ""
