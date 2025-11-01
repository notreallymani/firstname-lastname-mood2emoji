# Mood2Emoji - Kid-Safe Text-Mood Detector

A simple, kid-friendly web application that analyzes text sentiment and returns emoji responses with explanations. Built with Streamlit and TextBlob for educational purposes, suitable for students aged 12-16.

## 📋 What This Project Does

Mood2Emoji is an interactive web app that:
- Takes a sentence as input
- Analyzes the emotional tone (sentiment) using TextBlob
- Returns a kid-friendly emoji (😀 for happy, 😐 for neutral, 😞 for sad)
- Provides a simple one-line explanation
- Includes safety filters to keep content age-appropriate
- Features a "Teacher Mode" that shows how the app works internally

## 🎓 How Kids Learn From It

This project introduces students to several key concepts:
- **Sentiment Analysis**: Understanding how computers can detect emotions in text
- **Natural Language Processing (NLP)**: Basic introduction to processing human language
- **Web Applications**: Building interactive tools with Streamlit
- **Threshold Logic**: How computers make decisions using numerical thresholds
- **Safety in Tech**: Importance of content filtering and responsible AI

Students will see how simple Python code can create a useful, interactive application that processes human language and provides meaningful feedback.

## 🚀 Setup and Run Instructions

### Prerequisites
- Python 3.9 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```
   
   **Activate the virtual environment:**
   - On Windows: `venv\Scripts\activate`
   - On Mac/Linux: `source venv/bin/activate`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   This will install:
   - `streamlit` (required)
   - `textblob` (required - primary sentiment analysis method)
   
   **Note:** TextBlob requires NLTK data. After installation, TextBlob will automatically download required data on first use. If you encounter issues, you can manually download NLTK data:
   ```python
   import nltk
   nltk.download('punkt')
   nltk.download('brown')
   ```
   
   **If you have network connectivity issues installing TextBlob:**
   - The app includes a rule-based fallback that works without TextBlob
   - However, TextBlob is the recommended and primary method per assignment requirements
   - Try installing when network is available: `pip install textblob`

4. **Run the application**
   ```bash
   streamlit run app.py
   ```
   
   **Alternative:** If `streamlit` command is not recognized, try:
   ```bash
   python -m streamlit run app.py
   ```

5. **Open your browser**
   - The app will automatically open in your default browser
   - If not, navigate to `http://localhost:8501`

### Alternative: Quick Start (without virtual environment)
```bash
pip install streamlit
# Optional: pip install textblob (for better accuracy, but not required)
python -m streamlit run app.py
```

### Network Issues?

If you're having network connectivity issues installing TextBlob:
- **Don't worry!** The app works perfectly without it
- It will automatically use a rule-based sentiment analysis approach
- All features (safety filters, Teacher Mode, emoji output) work the same way
- The rule-based approach counts positive/negative words to determine sentiment

## 👨‍🏫 How to Teach This in 60 Minutes

### Lesson Structure

**Part 1: Introduction (10 minutes)**
- Show the live app and demonstrate it with examples
- Ask students: "How do you think computers understand emotions in text?"
- Explain that we're going to build a simple version of this

**Part 2: Core Concepts (15 minutes)**
- **Sentiment Analysis**: Explain that computers can assign numbers to words/sentences
  - Positive words → positive numbers
  - Negative words → negative numbers
  - Neutral words → numbers near zero
- **Show the Teacher Mode diagram** from the app
- Explain **thresholds**: If score > 0.05 = happy, if < -0.05 = sad, else = neutral

**Part 3: Hands-On Activity (25 minutes)**
- Have students test the app with various sentences:
  - "I love coding!" → 😀
  - "I'm sad today." → 😞
  - "The sky is blue." → 😐
- Ask them to predict the emoji before clicking "Analyze"
- Discuss why some sentences might be unexpected (e.g., sarcasm)
- Explore Teacher Mode to see the actual polarity scores

**Part 4: Discussion & Wrap-up (10 minutes)**
- Discuss limitations (can't detect sarcasm, context matters)
- Talk about real-world applications (social media analysis, customer feedback)
- Emphasize the importance of safety filters
- Encourage questions

### Key Learning Points to Emphasize
1. Computers process language as numbers (sentiment scores)
2. Thresholds help make decisions (like an if-else statement)
3. Safety is important - filters help protect users
4. Simple tools can be powerful when used correctly

### Teaching Tips
- Use relatable examples (favorite activities, school experiences)
- Encourage experimentation - try weird sentences!
- Show that it's not perfect (good teaching moment about AI limitations)
- Connect to real-world uses they know (emojis in messages, app reviews)

## ⚠️ Known Limitations

1. **Sarcasm Detection**: The app cannot detect sarcasm. "I love being late!" might be analyzed as positive even though it's meant sarcastically.

2. **Negation Handling**: The app handles basic negations like "not", "without", "never", but complex negations or long-distance dependencies might not be fully captured.

3. **Context Dependency**: Short sentences without context can be misinterpreted. "Not bad" might be seen as slightly negative when it's actually positive. Sometimes words like "accepted" or "approved" might score lower than expected if the sentence is very short.

4. **Language Support**: Currently optimized for English. Other languages may not work as well.

5. **Simple Bad Word Filter**: The included filter is basic and may miss some inappropriate content. In a production environment, a more comprehensive solution would be needed.

6. **No Learning/Adaptation**: The app uses fixed rules and doesn't learn from user input.

7. **Emoji Selection**: Only three emojis are used. Real-world applications might use more nuanced responses.

8. **Text Length**: Very short text (1-2 words) may not provide reliable sentiment analysis.

### Why These Limitations Matter for Learning
These limitations are actually great teaching opportunities! They show students that:
- AI tools aren't perfect
- Human judgment is still important
- Building better AI requires continuous improvement
- Understanding limitations helps us use technology responsibly

## 🔧 Technical Details

### How It Works
1. User enters text in the input box
2. Safety filter checks for inappropriate content
3. If safe, TextBlob analyzes the sentiment (polarity: -1 to +1)
4. Polarity is mapped to emoji using thresholds:
   - > 0.05 → 😀 (happy)
   - < -0.05 → 😞 (sad)
   - Otherwise → 😐 (neutral)
5. Result displayed with explanation

### Technologies Used
- **Streamlit**: Web framework for Python apps
- **TextBlob**: Natural language processing library for sentiment analysis (primary method)
- **Rule-Based Analysis**: Word-counting approach (fallback only - used if TextBlob is unavailable)
- **Python 3.9+**: Programming language

**Note:** The app primarily uses TextBlob for sentiment analysis as specified in the assignment. If TextBlob cannot be installed due to network issues, the app will automatically fall back to rule-based analysis, but TextBlob is the recommended and intended method.

## 📚 Additional Resources for Students

- **TextBlob Documentation**: https://textblob.readthedocs.io/
- **Streamlit Tutorials**: https://docs.streamlit.io/
- **Sentiment Analysis Explained**: Various online tutorials about NLP basics

## 🛡️ Safety Features

- Basic profanity filter for inappropriate words
- Excessive punctuation detection (spam prevention)
- Neutral fallback for inappropriate content
- All responses are age-appropriate

## 📝 Credits

- Built using [Streamlit](https://streamlit.io/)
- Sentiment analysis powered by [TextBlob](https://textblob.readthedocs.io/)
- Designed for educational purposes

## 📄 License

This project is created for educational purposes. Feel free to use and modify for learning.

---

**Happy Learning! 😊**

For questions or issues, please check the code comments or refer to the Streamlit and TextBlob documentation.

