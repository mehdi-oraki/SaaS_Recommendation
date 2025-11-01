"""Download TextBlob corpora."""
import subprocess
import sys

def main():
    """Download TextBlob corpora for sentiment analysis."""
    print("Downloading TextBlob corpora...")
    try:
        subprocess.run([sys.executable, "-m", "textblob.download_corpora"], check=True)
        print("✓ Corpora downloaded successfully!")
    except subprocess.CalledProcessError as e:
        print(f"✗ Error downloading corpora: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

