# Mood2Emoji - Text sentiment analyzer
# Simple app that analyzes text and returns emojis based on mood
# For educational use, ages 12-16

import streamlit as st
import re

# Try to use TextBlob for sentiment analysis
try:
    from textblob import TextBlob
    HAS_TEXTBLOB = True
except ImportError:
    HAS_TEXTBLOB = False

st.set_page_config(
    page_title="Mood2Emoji - Text Mood Detector",
    page_icon="😊",
    layout="centered"
)

# Basic bad words filter
BAD_WORDS = [
    "stupid", "hate", "kill", "die", "damn", "hell",
    "violence", "fight", "hurt",
]

# Word lists for rule-based sentiment (when TextBlob isn't available)
POSITIVE_WORDS = [
    # Core positive emotions
    "love", "like", "great", "good", "happy", "joy", "excited", "amazing",
    "wonderful", "fantastic", "awesome", "brilliant", "excellent", "fun",
    "enjoy", "delight", "pleasure", "wonder", "smile", "laugh", "best",
    "perfect", "beautiful", "nice", "cool", "sweet", "glad", "fine", "well",
    # Success and achievement
    "accepted", "approved", "agreed", "yes", "congratulations", "success",
    "succeed", "won", "victory", "achieved", "completed", "finished", "done",
    "accomplished", "passed", "winner", "champion", "hero", "star",
    # Gratitude and appreciation
    "grateful", "thankful", "appreciate", "proud", "pleased", "satisfied",
    "thanks", "thank", "gratitude", "appreciation", "blessed", "lucky",
    # Motivation and enthusiasm
    "passion", "passionate", "dedicated", "enthusiastic", "motivated", "inspired",
    "energetic", "eager", "determined", "committed", "focused", "driven",
    "ambitious", "confident", "hopeful", "optimistic", "positive", "upbeat",
    # Celebration and happiness
    "party", "parties", "celebration", "celebrate", "festival",
    "festive", "rejoice", "cheerful", "merry", "jolly", "cheer",
    # Comfort and satisfaction
    "comfortable", "relaxed", "peaceful", "calm", "serene", "tranquil",
    "content", "fulfilled", "blissful", "ecstatic", "thrilled", "elated",
    # Quality and goodness
    "superior", "outstanding", "remarkable", "exceptional", "marvelous",
    "splendid", "magnificent", "glorious", "superb", "fabulous", "incredible",
    "phenomenal", "stunning", "gorgeous", "lovely", "charming", "attractive",
    # Progress and improvement
    "better", "improved", "upgraded", "enhanced", "boosted", "increased",
    "growing", "developing", "progressing", "advancing", "rising", "soaring",
    # Approval and acceptance
    "correct", "right", "proper", "suitable", "appropriate", "desirable",
    "welcome", "favorite", "preferred", "chosen", "selected", "picked"
]

NEGATIVE_WORDS = [
    # Core negative emotions
    "hate", "sad", "bad", "terrible", "awful", "horrible", "angry", "mad",
    "upset", "frustrated", "worried", "scared", "afraid", "fear", "disappointed",
    "depressed", "lonely", "hurt", "pain", "tired", "bored", "annoyed",
    # Strong negative feelings
    "disgusted", "disgusting", "revolting", "nasty", "vile", "disgust",
    "miserable", "unhappy", "sorrow", "grief", "despair", "hopeless", "helpless",
    "devastated", "crushed", "broken", "defeated", "overwhelmed", "stressed",
    # Fear and anxiety
    "anxious", "anxiety", "panic", "terror", "terrified", "frightened",
    "nervous", "uneasy", "worried", "concerned", "troubled", "bothered", "disturbed",
    # Anger and frustration
    "furious", "rage", "raging", "irritated", "irritable", "annoyed", "bothered",
    "frustrated", "frustration", "aggravated", "agitated", "hostile", "bitter",
    # Sadness and depression
    "melancholy", "gloomy", "grim", "dreary", "somber", "mournful", "tearful",
    "downcast", "dejected", "despondent", "disheartened", "discouraged",
    # Physical discomfort
    "sleepless", "insomnia", "exhausted", "fatigued", "weary", "restless",
    "wakeful", "unrested", "sleep-deprived", "sleeplessness", "drained", "worn",
    "sick", "ill", "unwell", "weak", "faint", "dizzy", "nauseous", "queasy",
    # Time and waste
    "waste", "wasting", "wasted", "wastes", "pointless", "useless",
    "meaningless", "futile", "hopeless", "vain", "worthless",
    # Rejection and failure
    "rejected", "rejection", "failed", "failure", "defeat", "lost", "losing",
    "missed", "missing", "wrong", "incorrect", "mistake", "error", "fault",
    "blame", "guilty", "ashamed", "embarrassed", "humiliated", "shame",
    # Conflict and problems
    "fight", "fighting", "argument", "conflict", "quarrel", "dispute", "trouble",
    "problem", "issues", "difficulty", "challenge", "obstacle", "barrier",
    "crisis", "emergency", "disaster", "catastrophe", "tragedy", "accident",
    # Negative qualities
    "ugly", "hideous", "disgusting", "repulsive", "offensive", "rude", "mean",
    "cruel", "harsh", "brutal", "savage", "vicious", "wicked", "evil", "sinful",
    "corrupt", "rotten", "spoiled", "ruined", "destroyed", "broken", "damaged",
    # Disappointment
    "letdown", "dissatisfied", "displeased", "unhappy", "uncomfortable",
    "uneasy", "awkward", "embarrassing", "unpleasant", "disagreeable"
]

NEGATION_WORDS = [
    "not", "no", "never", "don't", "doesn't", "won't", "can't", "isn't", "aren't",
    "without", "lacking", "missing", "absence", "absent", "devoid"
]

# Neutral words that don't strongly indicate sentiment
NEUTRAL_WORDS = [
    # Common neutral words
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "could", "should",
    # Articles and prepositions
    "in", "on", "at", "to", "for", "of", "with", "by", "from", "about", "into",
    "through", "during", "including", "against", "among", "throughout", "despite",
    # Connectors
    "and", "or", "but", "if", "than", "that", "this", "these", "those", "it",
    # Time references (neutral context)
    "today", "yesterday", "tomorrow", "now", "then", "when", "while", "after", "before",
    "morning", "afternoon", "evening", "night", "day", "week", "month", "year",
    # Common verbs (neutral)
    "said", "says", "tell", "told", "ask", "asked", "see", "saw", "get", "got",
    "make", "made", "take", "took", "come", "came", "go", "went", "know", "knew",
    "think", "thought", "look", "looked", "seem", "seemed", "feel", "felt",
    # Objects and things (neutral)
    "thing", "things", "stuff", "way", "time", "place", "person", "people",
    "word", "words", "sentence", "text", "message", "information", "data",
    # Neutral descriptors
    "same", "different", "other", "another", "some", "any", "all", "every", "each",
    "both", "either", "neither", "more", "most", "less", "least", "same",
    # Neutral states
    "normal", "usual", "regular", "typical", "standard", "common", "average",
    "ordinary", "plain", "simple", "basic", "general", "overall"
]

def detect_spam(text):
    """
    Detect spam patterns in text.
    Returns True if spam is detected.
    
    Common spam indicators:
    - Excessive punctuation (!!!, ???)
    - Repeated characters (aaaa, 1111)
    - All caps text (SHOUTING)
    - Too many special characters
    - Repeated words/phrases
    - Suspicious URLs
    - Very short with links
    """
    if not text or len(text.strip()) == 0:
        return False
    
    text_lower = text.lower()
    
    # 1. Check for excessive punctuation (3+ of same type)
    if len(re.findall(r'[!?.]{3,}', text)) > 2:
        return True
    
    # 2. Check for repeated characters (like "aaaa" or "1111")
    if re.search(r'(.)\1{4,}', text):
        return True
    
    # 3. Check for all caps (more than 70% uppercase)
    uppercase_count = sum(1 for c in text if c.isupper())
    if len(text) > 10 and uppercase_count / len(text) > 0.7:
        return True
    
    # 4. Check for too many special characters (more than 30%)
    special_chars = sum(1 for c in text if not c.isalnum() and not c.isspace())
    if len(text) > 10 and special_chars / len(text) > 0.3:
        return True
    
    # 5. Check for repeated words (same word 3+ times in short text)
    words = re.findall(r'\b\w+\b', text_lower)
    if len(words) > 0:
        word_counts = {}
        for word in words:
            word_counts[word] = word_counts.get(word, 0) + 1
        if max(word_counts.values()) >= 3 and len(words) < 20:
            return True
    
    # 6. Check for suspicious URL patterns (common spam)
    url_patterns = [
        r'http[s]?://[^\s]+',
        r'www\.[^\s]+',
        r'[^\s]+\.(com|net|org|xyz)[^\s]*',
    ]
    url_count = sum(len(re.findall(pattern, text_lower)) for pattern in url_patterns)
    if url_count > 2:
        return True
    
    # 7. Very short text with URL (likely spam)
    if len(text) < 20 and url_count > 0:
        return True
    
    # 8. Check for excessive repeated phrases
    if len(text) > 50:
        # Check for same 3+ word phrase repeated
        words_lower = re.findall(r'\b\w+\b', text_lower)
        if len(words_lower) >= 6:
            for i in range(len(words_lower) - 2):
                phrase = ' '.join(words_lower[i:i+3])
                if text_lower.count(phrase) >= 2:
                    return True
    
    return False

def contains_inappropriate_content(text):
    """Check if text has inappropriate words or spam patterns."""
    text_lower = text.lower()
    
    # Check for bad words
    for word in BAD_WORDS:
        if word in text_lower:
            return True
    
    # Check for spam patterns
    if detect_spam(text):
        return True
    
    return False

def analyze_sentiment_textblob(text):
    """Use TextBlob to get sentiment score."""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    return polarity, subjectivity

def analyze_sentiment_rule_based(text):
    """Fallback method: count positive/negative words to determine sentiment."""
    text_lower = text.lower()
    words = re.findall(r'\b\w+\b', text_lower)
    
    positive_count = 0
    negative_count = 0
    negation_found = False
    sentiment_word_count = 0
    
    for word in words:
        # Skip neutral words for sentiment calculation
        if word in NEUTRAL_WORDS:
            continue
        
        if word in NEGATION_WORDS:
            negation_found = True
            continue
        
        if word in POSITIVE_WORDS:
            sentiment_word_count += 1
            if negation_found:
                negative_count += 1
            else:
                positive_count += 1
            negation_found = False
        elif word in NEGATIVE_WORDS:
            sentiment_word_count += 1
            if negation_found:
                positive_count += 1
            else:
                negative_count += 1
            negation_found = False
        
        if word not in NEGATION_WORDS:
            negation_found = False
    
    # Use sentiment word count for better accuracy (ignore neutral words)
    total_sentiment_words = max(sentiment_word_count, len([w for w in words if w not in NEUTRAL_WORDS]))
    
    if total_sentiment_words == 0:
        return 0.0, 0.5
    
    # Calculate scores based on sentiment words found
    if positive_count > 0 or negative_count > 0:
        # Boost sentiment when we have clear positive/negative words
        positive_score = positive_count * 2.0 / max(total_sentiment_words, 1)
        negative_score = negative_count * 2.0 / max(total_sentiment_words, 1)
    else:
        positive_score = positive_count / max(total_sentiment_words, 1)
        negative_score = negative_count / max(total_sentiment_words, 1)
    
    polarity = positive_score - negative_score
    polarity = max(-1.0, min(1.0, polarity))
    
    subjectivity = min(0.8, (positive_count + negative_count) / max(total_sentiment_words, 1))
    
    return polarity, subjectivity

def analyze_sentiment(text):
    """Main sentiment analysis function - uses TextBlob if available."""
    if HAS_TEXTBLOB:
        polarity, subjectivity = analyze_sentiment_textblob(text)
        # Also check with rule-based to catch words TextBlob might miss
        rule_polarity, _ = analyze_sentiment_rule_based(text)
        # If rule-based finds stronger sentiment, use average or rule-based
        if abs(rule_polarity) > 0.15 and abs(polarity) < 0.1:
            # Rule-based found clear sentiment but TextBlob missed it
            polarity = rule_polarity * 0.7 + polarity * 0.3
        return polarity, subjectivity
    else:
        return analyze_sentiment_rule_based(text)

def get_mood_emoji(polarity):
    """Convert sentiment score to emoji."""
    if polarity > 0.05:
        return "😀", "Sounds happy!"
    elif polarity < -0.05:
        return "😞", "Sounds sad or worried."
    else:
        return "😐", "Sounds neutral or balanced."

def create_teacher_diagram():
    """Show how the app works in teacher mode."""
    st.subheader("📊 How the App Works")
    
    if HAS_TEXTBLOB:
        method_name = "TextBlob Analysis"
    else:
        method_name = "Rule-Based Analysis"
    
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
         ├─→ Positive (>0.05) ────→ 😀               │
         ├─→ Negative (<-0.05) ────→ 😞              │
         └─→ Neutral ──────────→ 😐 ←──────────────┘
         │
         ▼
    Display Result + Explanation
    ```
    """)
    
    st.markdown("### Key Concepts:")
    st.markdown("""
    - **Sentiment Analysis**: Determining emotional tone in text
    - **Polarity**: Score from -1 (negative) to +1 (positive)
    - **Safety Filter**: Checks text for inappropriate content
    - **Threshold**: ±0.05 to decide between positive, negative, and neutral
    """)
    
    if not HAS_TEXTBLOB:
        st.info("ℹ️ Using rule-based analysis: counting positive and negative words.")

# Main UI
st.title("😊 Mood2Emoji")
st.markdown("### Analyze the mood of your text!")
st.markdown("Enter a sentence below and see what emoji it gets. 👇")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    teacher_mode = st.checkbox("Teacher Mode", help="Show how the app works internally")
    
    st.markdown("---")
    st.markdown("### 📚 About")
    if HAS_TEXTBLOB:
        st.markdown("""
        This app uses **TextBlob** for sentiment analysis.
        
        How it works:
        1. Enter a sentence
        2. App checks if it's appropriate
        3. TextBlob analyzes sentiment
        4. Shows emoji and explanation
        
        Safe & Kid-Friendly! 🛡️
        """)
    else:
        st.warning("⚠️ **TextBlob not installed.** Install with: `pip install textblob`")
        st.markdown("""
        Using rule-based fallback mode.
        
        How it works:
        1. Enter a sentence
        2. App checks if it's appropriate
        3. Counts positive/negative words
        4. Shows emoji and explanation
        
        Note: TextBlob is recommended.
        
        Safe & Kid-Friendly! 🛡️
        """)

user_text = st.text_area(
    "Enter your sentence:",
    placeholder="Type a sentence here... (e.g., 'I love coding!' or 'Today is a great day!')",
    height=100
)

if st.button("Analyze Mood", type="primary"):
    if not user_text.strip():
        st.warning("⚠️ Please enter some text first!")
    else:
        if contains_inappropriate_content(user_text):
            st.info("🛡️ Safety Check: Let's keep our messages positive and respectful!")
            emoji = "😐"
            explanation = "Neutral response for safety."
        else:
            polarity, subjectivity = analyze_sentiment(user_text)
            emoji, explanation = get_mood_emoji(polarity)
            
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
                
                if -0.05 <= polarity <= 0.05:
                    st.info(f"""
                    **Why Neutral?** Polarity score ({polarity:.2f}) is between -0.05 and +0.05.
                    {'**Note:** Sometimes words like "accepted" or "approved" might score lower than expected:' if HAS_TEXTBLOB else '**Note:** Rule-based mode recognizes "accepted", "approved", "agreed" as positive words.'}
                    {'' if not HAS_TEXTBLOB else '- TextBlob might need more context\n- Short sentences sometimes get lower scores\n- This is a limitation we discuss in the lesson!'}
                    """)
                elif polarity > 0.05:
                    st.success(f"✅ **Positive!** Score of {polarity:.2f} indicates positive sentiment.")
                else:
                    st.warning(f"⚠️ **Negative.** Score of {polarity:.2f} indicates negative sentiment.")
        
        st.markdown("---")
        st.markdown("### Result")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(f"<div style='text-align: center; font-size: 80px;'>{emoji}</div>", 
                       unsafe_allow_html=True)
            st.markdown(f"<div style='text-align: center; font-size: 20px; margin-top: 10px;'>{explanation}</div>", 
                       unsafe_allow_html=True)

if teacher_mode:
    st.markdown("---")
    create_teacher_diagram()

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    Made with ❤️ for learning | Safe & Kid-Friendly
</div>
""", unsafe_allow_html=True)
