#!/bin/bash
# Simple Node.js installer for macOS (no Homebrew needed)

echo "=================================="
echo "Installing Node.js"
echo "=================================="
echo ""

# Check if already installed
if command -v node &> /dev/null; then
    echo "✅ Node.js is already installed: $(node --version)"
    echo "✅ npm is already installed: $(npm --version)"
    exit 0
fi

# Detect architecture
ARCH=$(uname -m)
if [ "$ARCH" = "arm64" ]; then
    NODE_ARCH="arm64"
    echo "Detected: Apple Silicon (M1/M2/M3)"
else
    NODE_ARCH="x64"
    echo "Detected: Intel Mac"
fi
echo ""

# Node.js LTS version
NODE_VERSION="v20.11.0"
NODE_PKG="node-${NODE_VERSION}-darwin-${NODE_ARCH}"
DOWNLOAD_URL="https://nodejs.org/dist/${NODE_VERSION}/${NODE_PKG}.tar.gz"

echo "Downloading Node.js ${NODE_VERSION}..."
echo "URL: $DOWNLOAD_URL"
echo ""

# Create temp directory
TMP_DIR=$(mktemp -d)
echo "Working in: $TMP_DIR"

# Download
cd "$TMP_DIR"
curl -# -L -o node.tar.gz "$DOWNLOAD_URL"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Download failed!"
    echo "Please check your internet connection"
    rm -rf "$TMP_DIR"
    exit 1
fi

echo ""
echo "✅ Download complete"
echo "Extracting archive..."

# Extract
tar -xzf node.tar.gz

if [ $? -ne 0 ]; then
    echo "❌ Extraction failed"
    rm -rf "$TMP_DIR"
    exit 1
fi

echo "✅ Extraction complete"
echo ""
echo "Installing to /usr/local..."
echo "(You may need to enter your password)"
echo ""

# Install
sudo mkdir -p /usr/local/bin
sudo mkdir -p /usr/local/lib

sudo cp -R "${NODE_PKG}/bin/"* /usr/local/bin/ 2>/dev/null || true
sudo cp -R "${NODE_PKG}/lib/"* /usr/local/lib/ 2>/dev/null || true
sudo cp -R "${NODE_PKG}/include" /usr/local/ 2>/dev/null || true
sudo cp -R "${NODE_PKG}/share" /usr/local/ 2>/dev/null || true

# Cleanup
cd ~
rm -rf "$TMP_DIR"

# Verify
echo ""
if command -v node &> /dev/null; then
    echo "=================================="
    echo "✅ Installation Successful!"
    echo "=================================="
    echo ""
    echo "Node.js: $(node --version)"
    echo "npm: $(npm --version)"
    echo ""
    echo "You can now run the scraper:"
    echo "cd /Users/mthompson/Projects/YTscraper"
    echo "python3 yt_repo_scraper.py 'CHANNEL_URL' --limit 10"
else
    echo "❌ Installation completed but node not found in PATH"
    echo "Try closing and reopening your terminal"
fi
