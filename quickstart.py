"""Quick start script to test the application."""
import sys

def main():
    """Run quick start instructions."""
    print("\n" + "="*60)
    print("🚀 SaaS Advisor - Quick Start")
    print("="*60)
    
    print("\n1️⃣  Install dependencies:")
    print("   pip install -r requirements.txt")
    
    print("\n2️⃣  Download TextBlob corpora:")
    print("   python setup_corpora.py")
    
    print("\n3️⃣  Run the application:")
    print("   streamlit run app.py")
    
    print("\n4️⃣  Open your browser:")
    print("   http://localhost:8501")
    
    print("\n" + "="*60)
    print("✅ Setup complete! Happy coding!")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()

