#!/bin/bash
# Installation script for SaaS Advisor

echo "=========================================="
echo "🚀 SaaS Advisor - Installation Script"
echo "=========================================="
echo ""

# Check Python version
echo "📋 Checking Python version..."
python3 --version || { echo "❌ Python 3 not found. Please install Python 3.9 or higher."; exit 1; }

# Create virtual environment
echo ""
echo "🔧 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Download TextBlob corpora
echo ""
echo "📚 Downloading TextBlob corpora..."
python setup_corpora.py

echo ""
echo "=========================================="
echo "✅ Installation complete!"
echo "=========================================="
echo ""
echo "To run the application:"
echo "  1. Activate the virtual environment: source venv/bin/activate"
echo "  2. Run: streamlit run app.py"
echo "  3. Open: http://localhost:8501"
echo ""

