# Installing TextBlob

TextBlob is the **primary and required** sentiment analysis method for this assignment.

## Standard Installation

```bash
pip install textblob
```

## If You Have Network Issues

### Option 1: Try Again Later
TextBlob is installed from PyPI. If you're experiencing network connectivity issues:
1. Check your internet connection
2. Wait a few minutes and try again
3. Ensure your firewall isn't blocking pip

### Option 2: Manual Download
If pip continues to fail, you can try:
1. Download TextBlob manually from: https://pypi.org/project/textblob/
2. Or use: `pip install --timeout 100 textblob`

### Option 3: Alternative Mirror
Try using a different PyPI mirror:
```bash
pip install -i https://pypi.org/simple/ textblob
```

## After Installation

TextBlob requires NLTK data. On first use, it will automatically download required data. If automatic download fails, you can manually download:

```python
import nltk
nltk.download('punkt')
nltk.download('brown')
```

## Verify Installation

Test that TextBlob is working:
```python
from textblob import TextBlob
test = TextBlob("I love coding!")
print(test.sentiment)  # Should show: Sentiment(polarity=0.5, subjectivity=0.6)
```

## Running Without TextBlob

The app includes a rule-based fallback that works without TextBlob, but **TextBlob is the primary method** as specified in the assignment requirements. The fallback is only for cases where TextBlob cannot be installed due to network issues.

