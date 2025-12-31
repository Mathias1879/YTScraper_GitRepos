#!/bin/bash
# Install Node.js to user's home directory (no sudo required)

echo "=================================="
echo "Installing Node.js (User Install)"
echo "=================================="
echo ""

# Check if already installed
if command -v node &> /dev/null; then
    echo "✅ Node.js is already installed: $(node --version)"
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

# Setup directories
INSTALL_DIR="$HOME/.local"
BIN_DIR="$INSTALL_DIR/bin"
LIB_DIR="$INSTALL_DIR/lib"

mkdir -p "$BIN_DIR"
mkdir -p "$LIB_DIR"

# Node.js LTS version
NODE_VERSION="v20.11.0"
NODE_PKG="node-${NODE_VERSION}-darwin-${NODE_ARCH}"
DOWNLOAD_URL="https://nodejs.org/dist/${NODE_VERSION}/${NODE_PKG}.tar.gz"

echo "Downloading Node.js ${NODE_VERSION}..."
echo ""

# Download
TMP_DIR=$(mktemp -d)
cd "$TMP_DIR"

curl -# -L -o node.tar.gz "$DOWNLOAD_URL"

if [ $? -ne 0 ]; then
    echo "❌ Download failed"
    rm -rf "$TMP_DIR"
    exit 1
fi

echo ""
echo "✅ Download complete"
echo "Extracting..."

# Extract
tar -xzf node.tar.gz

if [ $? -ne 0 ]; then
    echo "❌ Extraction failed"
    rm -rf "$TMP_DIR"
    exit 1
fi

echo "✅ Extracted"
echo "Installing to $INSTALL_DIR..."

# Install (no sudo needed)
cp -R "${NODE_PKG}/bin/"* "$BIN_DIR/"
cp -R "${NODE_PKG}/lib/"* "$LIB_DIR/"
cp -R "${NODE_PKG}/include" "$INSTALL_DIR/" 2>/dev/null || true
cp -R "${NODE_PKG}/share" "$INSTALL_DIR/" 2>/dev/null || true

# Cleanup
cd ~
rm -rf "$TMP_DIR"

# Add to PATH if not already there
SHELL_RC=""
if [ -f "$HOME/.zshrc" ]; then
    SHELL_RC="$HOME/.zshrc"
elif [ -f "$HOME/.bashrc" ]; then
    SHELL_RC="$HOME/.bashrc"
fi

if [ -n "$SHELL_RC" ]; then
    if ! grep -q "$BIN_DIR" "$SHELL_RC"; then
        echo "" >> "$SHELL_RC"
        echo "# Added by YTscraper Node.js installer" >> "$SHELL_RC"
        echo "export PATH=\"$BIN_DIR:\$PATH\"" >> "$SHELL_RC"
        echo "✅ Added to PATH in $SHELL_RC"
    fi
fi

# Set PATH for current session
export PATH="$BIN_DIR:$PATH"

echo ""
if command -v node &> /dev/null; then
    echo "=================================="
    echo "✅ Installation Successful!"
    echo "=================================="
    echo ""
    echo "Node.js: $(node --version)"
    echo "npm: $(npm --version)"
    echo ""
    echo "Installation location: $INSTALL_DIR"
    echo ""
    echo "IMPORTANT: Run this command to use node in current terminal:"
    echo "export PATH=\"$BIN_DIR:\$PATH\""
    echo ""
    echo "Or open a new terminal window."
else
    echo "❌ Installation failed"
    echo "Installed to: $INSTALL_DIR"
    echo ""
    echo "Try running:"
    echo "export PATH=\"$BIN_DIR:\$PATH\""
fi
