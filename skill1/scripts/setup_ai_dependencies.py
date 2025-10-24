#!/usr/bin/env python3
"""
Setup script for AI/ML dependencies.
"""

import subprocess
import sys
from pathlib import Path


def run_command(command: str, description: str) -> bool:
    """Run a command and return success status."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(
            command.split(),
            check=True,
            capture_output=True,
            text=True
        )
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"   Error: {e}")
        if e.stdout:
            print(f"   Output: {e.stdout}")
        if e.stderr:
            print(f"   Stderr: {e.stderr}")
        return False


def setup_spacy():
    """Setup spaCy language model."""
    print("\n🚀 Setting up spaCy...")

    # Install spaCy
    if not run_command("pip install spacy>=3.4.0", "Installing spaCy"):
        return False

    # Download language model
    if not run_command(
        "python -m spacy download en_core_web_md",
        "Downloading spaCy English model"
    ):
        return False

    # Also download Chinese model for Chinese text processing
    if not run_command(
        "python -m spacy download zh_core_web_sm",
        "Downloading spaCy Chinese model"
    ):
        return False

    return True


def setup_sentence_transformers():
    """Setup sentence transformers."""
    print("\n🔄 Setting up sentence transformers...")

    if not run_command(
        "pip install sentence-transformers>=2.2.0",
        "Installing sentence transformers"
    ):
        return False

    return True


def setup_additional_nlp():
    """Setup additional NLP libraries."""
    print("\n📝 Setting up additional NLP libraries...")

    libraries = [
        "nltk>=3.7",
        "jieba>=0.42.1",
        "transformers>=4.21.0",
        "torch>=1.12.0",
        "scikit-learn>=1.1.0"
    ]

    for lib in libraries:
        if not run_command(f"pip install {lib}", f"Installing {lib}"):
            print(f"⚠️  Warning: Failed to install {lib}")

    return True


def setup_nltk_data():
    """Setup NLTK data."""
    print("\n📚 Setting up NLTK data...")

    try:
        import nltk

        # Download required NLTK data
        nltk_data = [
            'punkt',
            'stopwords',
            'wordnet',
            'averaged_perceptron_tagger',
            'vader_lexicon'
        ]

        for data in nltk_data:
            try:
                nltk.download(data, quiet=True)
                print(f"✅ Downloaded NLTK data: {data}")
            except Exception as e:
                print(f"⚠️  Warning: Failed to download NLTK data {data}: {e}")

        return True
    except ImportError:
        print("❌ NLTK not installed. Please install it first.")
        return False


def verify_installation():
    """Verify that all dependencies are installed correctly."""
    print("\n🔍 Verifying installation...")

    try:
        import spacy
        print("✅ spaCy installed successfully")

        # Test spaCy models
        try:
            nlp_en = spacy.load("en_core_web_md")
            print("✅ spaCy English model loaded successfully")
        except OSError:
            print("❌ spaCy English model not found")
            return False

        try:
            nlp_zh = spacy.load("zh_core_web_sm")
            print("✅ spaCy Chinese model loaded successfully")
        except OSError:
            print("⚠️  spaCy Chinese model not found (optional)")

    except ImportError:
        print("❌ spaCy not installed")
        return False

    try:
        from sentence_transformers import SentenceTransformer
        print("✅ sentence-transformers installed successfully")
    except ImportError:
        print("❌ sentence-transformers not installed")
        return False

    try:
        import sklearn
        print("✅ scikit-learn installed successfully")
    except ImportError:
        print("❌ scikit-learn not installed")
        return False

    try:
        import transformers
        print("✅ transformers installed successfully")
    except ImportError:
        print("❌ transformers not installed")
        return False

    try:
        import torch
        print("✅ PyTorch installed successfully")
    except ImportError:
        print("❌ PyTorch not installed")
        return False

    return True


def main():
    """Main setup function."""
    print("🤖 AI Personal Writing Assistant - AI/ML Dependencies Setup")
    print("=" * 60)

    success = True

    # Setup spaCy
    if not setup_spacy():
        success = False

    # Setup sentence transformers
    if not setup_sentence_transformers():
        success = False

    # Setup additional NLP libraries
    setup_additional_nlp()

    # Setup NLTK data
    if not setup_nltk_data():
        success = False

    # Verify installation
    if not verify_installation():
        success = False

    print("\n" + "=" * 60)
    if success:
        print("🎉 AI/ML dependencies setup completed successfully!")
        print("\nNext steps:")
        print("1. Install application dependencies: pip install -r requirements.txt")
        print("2. Run the application: streamlit run src/ui/streamlit_app.py")
    else:
        print("❌ AI/ML dependencies setup failed!")
        print("\nPlease check the error messages above and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()