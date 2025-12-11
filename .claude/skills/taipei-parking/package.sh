#!/bin/bash
# Taipei Parking Skill - Packaging Script
# Creates a distributable archive of the skill

set -e

SKILL_NAME="taipei-parking"
VERSION="1.0.0"
OUTPUT_DIR="dist"
ARCHIVE_NAME="${SKILL_NAME}-skill-v${VERSION}.zip"

echo "📦 Packaging ${SKILL_NAME} skill..."

# Create dist directory
mkdir -p "$OUTPUT_DIR"

# Create temporary packaging directory
TEMP_DIR=$(mktemp -d)
PACKAGE_DIR="${TEMP_DIR}/${SKILL_NAME}"
mkdir -p "$PACKAGE_DIR"

echo "📁 Copying skill files..."

# Copy skill files
cp SKILL.md "$PACKAGE_DIR/"
cp README.md "$PACKAGE_DIR/"
cp reference.md "$PACKAGE_DIR/"

# Copy scripts directory
mkdir -p "$PACKAGE_DIR/scripts"
cp scripts/find_parking.py "$PACKAGE_DIR/scripts/"

# Copy parent project's API client (required dependency)
if [ -f "../../taipei_parking_api.py" ]; then
    cp ../../taipei_parking_api.py "$PACKAGE_DIR/"
    echo "✅ Included taipei_parking_api.py"
else
    echo "⚠️  Warning: taipei_parking_api.py not found at ../../taipei_parking_api.py"
    echo "   Users will need to install it separately"
fi

# Create installation script
cat > "$PACKAGE_DIR/install.sh" << 'EOF'
#!/bin/bash
# Installation script for taipei-parking skill

echo "Installing taipei-parking skill..."

# Determine installation target
if [ -d ".claude/skills" ]; then
    TARGET=".claude/skills/taipei-parking"
    echo "📍 Installing to project: $TARGET"
elif [ -d "$HOME/.claude/skills" ]; then
    TARGET="$HOME/.claude/skills/taipei-parking"
    echo "📍 Installing to global: $TARGET"
else
    echo "Creating $HOME/.claude/skills directory..."
    mkdir -p "$HOME/.claude/skills"
    TARGET="$HOME/.claude/skills/taipei-parking"
fi

# Create target directory
mkdir -p "$TARGET"

# Copy files
cp SKILL.md "$TARGET/"
cp README.md "$TARGET/"
cp reference.md "$TARGET/"
mkdir -p "$TARGET/scripts"
cp scripts/find_parking.py "$TARGET/scripts/"

# Copy API client if included
if [ -f "taipei_parking_api.py" ]; then
    cp taipei_parking_api.py "$TARGET/"
fi

chmod +x "$TARGET/scripts/find_parking.py"

echo "✅ Skill installed to: $TARGET"
echo ""
echo "Next steps:"
echo "1. Install Python dependencies: pip install requests beautifulsoup4"
echo "2. Start Claude Code: claude"
echo "3. Ask: '台北市政府附近有停車位嗎？'"
EOF

chmod +x "$PACKAGE_DIR/install.sh"

# Create requirements.txt
cat > "$PACKAGE_DIR/requirements.txt" << 'EOF'
requests>=2.31.0
beautifulsoup4>=4.12.0
EOF

# Create VERSION file
echo "$VERSION" > "$PACKAGE_DIR/VERSION"

# Create archive
echo "🗜️  Creating archive..."
cd "$TEMP_DIR"
zip -r "${ARCHIVE_NAME}" "${SKILL_NAME}"
mv "${ARCHIVE_NAME}" "${OLDPWD}/${OUTPUT_DIR}/"
cd "$OLDPWD"

# Cleanup
rm -rf "$TEMP_DIR"

# Calculate archive size
ARCHIVE_SIZE=$(ls -lh "${OUTPUT_DIR}/${ARCHIVE_NAME}" | awk '{print $5}')

echo ""
echo "✅ Package created successfully!"
echo "📦 Archive: ${OUTPUT_DIR}/${ARCHIVE_NAME}"
echo "📏 Size: ${ARCHIVE_SIZE}"
echo ""
echo "Distribution instructions:"
echo "1. Upload to GitHub releases:"
echo "   gh release create v${VERSION} ${OUTPUT_DIR}/${ARCHIVE_NAME}"
echo ""
echo "2. Users can install by:"
echo "   wget https://github.com/yourusername/repo/releases/download/v${VERSION}/${ARCHIVE_NAME}"
echo "   unzip ${ARCHIVE_NAME}"
echo "   cd ${SKILL_NAME}"
echo "   ./install.sh"
echo ""
echo "3. Or share the archive directly"
