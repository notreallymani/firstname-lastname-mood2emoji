"""
Kid-Safe Text-Mood Detector
A simple web app that analyzes text sentiment and returns kid-friendly emoji responses.
Suitable for students aged 12-16.
"""

import streamlit as st
import re

# Import TextBlob - primary sentiment analysis method
# Falls back to rule-based only if TextBlob installation fails
try:
    from textblob import TextBlob
    HAS_TEXTBLOB = True
except ImportError:
    HAS_TEXTBLOB = False
    # Warning will be shown when app runs if TextBlob is not installed

# Page configuration
st.set_page_config(
    page_title="Mood2Emoji - Text Mood Detector",
    page_icon="😊",
    layout="centered"
)

# Simple bad words filter (basic example - can be expanded)
# Note: In production, use a comprehensive profanity filter library
BAD_WORDS = [
    # Profanity and inappropriate terms (basic set for educational purposes)
    "stupid", "hate", "kill", "die", "damn", "hell",
    # Violence-related
    "violence", "fight", "hurt",
    # Inappropriate content indicators
    # (This is a minimal set - expand as needed for your use case)
]

# Rule-based sentiment word lists (fallback when TextBlob is not available)
POSITIVE_WORDS = [
    "love", "like", "great", "good", "happy", "joy", "excited", "amazing",
    "wonderful", "fantastic", "awesome", "brilliant", "excellent", "fun",
    "enjoy", "delight", "pleasure", "wonder", "smile", "laugh", "best",
    "perfect", "beautiful", "nice", "cool", "sweet", "awesome", "glad",
    # Achievement and approval words
    "accepted", "approved", "agreed", "yes", "congratulations", "success",
    "succeed", "won", "victory", "achieved", "completed", "finished",
    "grateful", "thankful", "appreciate", "proud", "pleased", "satisfied",
    # Enthusiasm and dedication words
    "passion", "passionate", "dedicated", "enthusiastic", "motivated", "inspired",
    "energetic", "eager", "determined", "committed", "focused", "driven",
    # Celebration and fun activity words
    "party", "parties", "celebration", "celebrate", "celebration", "festival",
    "festive", "rejoice", "cheerful", "merry", "jolly"
]

NEGATIVE_WORDS = [
    "hate", "sad", "bad", "terrible", "awful", "horrible", "angry", "mad",
    "upset", "frustrated", "worried", "scared", "afraid", "fear", "disappointed",
    "depressed", "lonely", "hurt", "pain", "tired", "bored", "annoyed",
    # Sleep-related negative words
    "sleepless", "insomnia", "exhausted", "fatigued", "weary", "restless",
    "wakeful", "unrested", "sleep-deprived", "sleeplessness"
]

NEGATION_WORDS = [
    "not", "no", "never", "don't", "doesn't", "won't", "can't", "isn't", "aren't",
    "without", "lacking", "missing", "absence", "absent", "devoid"
]

def contains_inappropriate_content(text):
    """Check if text contains inappropriate content."""
    text_lower = text.lower()
    # Check for bad words
    for word in BAD_WORDS:
        if word in text_lower:
            return True
    # Check for excessive punctuation (potential spam/abuse)
    if len(re.findall(r'[!?.]{3,}', text)) > 2:
        return True
    return False

def analyze_sentiment_textblob(text):
    """
    Analyze text sentiment using TextBlob.
    Returns sentiment polarity (-1 to 1) and subjectivity (0 to 1).
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    return polarity, subjectivity

def analyze_sentiment_rule_based(text):
    """
    Rule-based sentiment analysis (fallback when TextBlob is not available).
    Returns sentiment polarity (-1 to 1) and subjectivity (0 to 1).
    """
    text_lower = text.lower()
    words = re.findall(r'\b\w+\b', text_lower)
    
    positive_count = 0
    negative_count = 0
    negation_found = False
    
    for i, word in enumerate(words):
        # Check for negation
        if word in NEGATION_WORDS:
            negation_found = True
            continue
        
        # Check positive words
        if word in POSITIVE_WORDS:
            if negation_found:
                negative_count += 1
            else:
                positive_count += 1
            negation_found = False
        
        # Check negative words
        elif word in NEGATIVE_WORDS:
            if negation_found:
                positive_count += 1
            else:
                negative_count += 1
            negation_found = False
        
        # Reset negation if we've moved on
        if word not in NEGATION_WORDS:
            negation_found = False
    
    # Calculate polarity (-1 to 1)
    total_words = len(words)
    if total_words == 0:
        return 0.0, 0.5
    
    # Normalize scores
    positive_score = positive_count / max(total_words, 1)
    negative_score = negative_count / max(total_words, 1)
    
    polarity = positive_score - negative_score
    # Clamp to [-1, 1]
    polarity = max(-1.0, min(1.0, polarity))
    
    # Simple subjectivity estimate
    subjectivity = min(0.8, (positive_count + negative_count) / max(total_words, 1))
    
    return polarity, subjectivity

def analyze_sentiment(text):
    """
    Analyze text sentiment using available method.
    Returns sentiment polarity (-1 to 1) and subjectivity (0 to 1).
    """
    if HAS_TEXTBLOB:
        return analyze_sentiment_textblob(text)
    else:
        return analyze_sentiment_rule_based(text)

def get_mood_emoji(polarity):
    """
    Convert sentiment polarity to kid-friendly emoji and explanation.
    
    Args:
        polarity: float between -1 (negative) and 1 (positive)
    
    Returns:
        tuple: (emoji, explanation)
    """
    if polarity > 0.1:
        return "😀", "Sounds happy!"
    elif polarity < -0.1:
        return "😞", "Sounds sad or worried."
    else:
        return "😐", "Sounds neutral or balanced."

def create_teacher_diagram():
    """Create a simple diagram showing how the app works."""
    st.subheader("📊 How the App Works")
    
    # TextBlob is the primary method as per assignment requirements
    if HAS_TEXTBLOB:
        method_name = "TextBlob Analysis"
    else:
        method_name = "Rule-Based Analysis (Fallback)"
    
    st.markdown(f"""
    ```
    User Input Text
         │
         ▼
    [Safety Check] ────→ Inappropriate? ────→ 😐 "Let's keep it positive!"
         │                                          │
         │ (Safe)                                    │
         ▼                                          │
    [{method_name}]                            │
         │                                          │
         ├─→ Polarity: -1 to +1                     │
         │                                          │
         ▼                                          │
    [Sentiment Mapping]                            │
         │                                          │
         ├─→ Positive (>0.1) ────→ 😀               │
         ├─→ Negative (<-0.1) ────→ 😞              │
         └─→ Neutral ──────────→ 😐 ←──────────────┘
         │
         ▼
    Display Result + Explanation
    ```
    """)
    
    st.markdown("### Key Concepts:")
    st.markdown("""
    - **Sentiment Analysis**: The process of determining emotional tone in text
    - **Polarity**: A score from -1 (very negative) to +1 (very positive)
    - **Safety Filter**: Checks text before analysis to ensure it's appropriate
    - **Threshold**: We use ±0.1 to decide between positive, negative, and neutral
    """)
    
    if not HAS_TEXTBLOB:
        st.info("ℹ️ Using rule-based analysis: The app counts positive and negative words to determine sentiment.")

# Main app
st.title("😊 Mood2Emoji")
st.markdown("### Analyze the mood of your text!")
st.markdown("Enter a sentence below and see what emoji it gets. 👇")

# Sidebar for Teacher Mode
with st.sidebar:
    st.header("⚙️ Settings")
    teacher_mode = st.checkbox("Teacher Mode", help="Show how the app works internally")
    
    st.markdown("---")
    st.markdown("### 📚 About")
    if HAS_TEXTBLOB:
        st.markdown("""
        This app uses **TextBlob** to analyze text sentiment.
        
        **How it works:**
        1. You enter a sentence
        2. The app checks if it's appropriate
        3. TextBlob analyzes the sentiment
        4. An emoji and explanation are shown
        
        **Safe & Kid-Friendly!** 🛡️
        """)
    else:
        st.warning("⚠️ **TextBlob not installed.** Install with: `pip install textblob`")
        st.markdown("""
        Currently using rule-based fallback mode.
        
        **How it works:**
        1. You enter a sentence
        2. The app checks if it's appropriate
        3. The app counts positive/negative words
        4. An emoji and explanation are shown
        
        **Note:** TextBlob is the recommended primary method.
        
        **Safe & Kid-Friendly!** 🛡️
        """)

# Main input area
user_text = st.text_area(
    "Enter your sentence:",
    placeholder="Type a sentence here... (e.g., 'I love coding!' or 'Today is a great day!')",
    height=100
)

# Analyze button
if st.button("Analyze Mood", type="primary"):
    if not user_text.strip():
        st.warning("⚠️ Please enter some text first!")
    else:
        # Safety check
        if contains_inappropriate_content(user_text):
            st.info("🛡️ Safety Check: Let's keep our messages positive and respectful!")
            emoji = "😐"
            explanation = "Neutral response for safety."
        else:
            # Analyze sentiment
            polarity, subjectivity = analyze_sentiment(user_text)
            emoji, explanation = get_mood_emoji(polarity)
            
            # Show additional info in Teacher Mode
            if teacher_mode:
                st.markdown("---")
                st.markdown("### 📊 Analysis Details (Teacher Mode)")
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Polarity Score", f"{polarity:.2f}", 
                            help="Range: -1 (negative) to +1 (positive)")
                with col2:
                    st.metric("Subjectivity", f"{subjectivity:.2f}",
                            help="Range: 0 (objective) to 1 (subjective)")
                
                # Explain why neutral
                if -0.1 <= polarity <= 0.1:
                    st.info(f"""
                    **Why Neutral?** The polarity score ({polarity:.2f}) is between -0.1 and +0.1.
                    {'**Note:** Words like "accepted", "approved", "agreed" should be positive! If you see this, it might mean:' if HAS_TEXTBLOB else '**Note:** In rule-based mode, words like "accepted", "approved", "agreed" are now recognized as positive!'}
                    {'' if not HAS_TEXTBLOB else '- TextBlob might need more context to understand the sentiment fully\n- Short sentences sometimes get lower scores\n- This is a limitation we discuss in the lesson!'}
                    """)
                elif polarity > 0.1:
                    st.success(f"✅ **Positive detected!** Score of {polarity:.2f} indicates positive sentiment.")
                else:
                    st.warning(f"⚠️ **Negative detected.** Score of {polarity:.2f} indicates negative sentiment.")
        
        # Display result
        st.markdown("---")
        st.markdown("### Result")
        
        # Large emoji display
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(f"<div style='text-align: center; font-size: 80px;'>{emoji}</div>", 
                       unsafe_allow_html=True)
            st.markdown(f"<div style='text-align: center; font-size: 20px; margin-top: 10px;'>{explanation}</div>", 
                       unsafe_allow_html=True)

# Teacher Mode diagram
if teacher_mode:
    st.markdown("---")
    create_teacher_diagram()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    Made with ❤️ for learning | Safe & Kid-Friendly
</div>
""", unsafe_allow_html=True)
