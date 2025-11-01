# Lesson Plan: Build a Mood2Emoji App
## Introduction to Text Classification for Ages 12-16

**Duration:** 60 minutes  
**Age Group:** 12-16 years  
**Subject:** Computer Science / Programming / AI Basics  
**Prerequisites:** Basic computer literacy, no prior coding experience required

---

## Learning Objectives

By the end of this lesson, students will be able to:

1. **Understand** what sentiment analysis is and how it works at a basic level
2. **Explain** how computers can process human language as numbers
3. **Identify** real-world applications of sentiment analysis
4. **Use** a simple web application to analyze text sentiment
5. **Recognize** the importance of safety filters in technology
6. **Discuss** limitations of AI tools and why human judgment matters

---

## Topics Introduced

### 1. Sentiment Analysis
- What it is: The process of determining emotional tone in text
- Why it matters: Used in social media, customer reviews, mental health apps
- How it works: Converting words into numerical scores

### 2. Natural Language Processing (NLP) Basics
- Introduction to how computers process human language
- Text preprocessing and analysis
- Converting text to numerical values

### 3. Threshold-Based Decision Making
- Using numerical thresholds to make decisions
- If-else logic in action
- Finding the right balance (positive vs. negative vs. neutral)

### 4. Web Application Development
- Introduction to Streamlit
- Building interactive user interfaces
- Input/output processing

### 5. Safety in Technology
- Content filtering
- Age-appropriate technology design
- Responsible AI practices

---

## Topics in Detail

### Topic 1: Sentiment Analysis (15 minutes)

**What is Sentiment Analysis?**
- Sentiment analysis is a way for computers to understand the emotional tone of text
- Example: "I love ice cream!" → positive emotion
- Example: "I'm feeling sad today." → negative emotion
- Example: "The cat is sleeping." → neutral

**How It Works (Simplified):**
1. The computer reads each word in the sentence
2. Each word has a "sentiment score"
   - Positive words (love, happy, great) → positive scores
   - Negative words (sad, angry, bad) → negative scores
   - Neutral words (the, is, cat) → scores near zero
3. The scores are added up to get an overall "polarity"
4. Polarity ranges from -1 (very negative) to +1 (very positive)

**Real-World Examples:**
- Social media platforms analyzing post sentiment
- Companies reading customer reviews
- Mental health apps tracking mood through journal entries
- Email filtering for spam detection

**Hands-On Demonstration:**
- Show the app with example: "I love coding!"
- Explain that TextBlob analyzes each word
- Show the polarity score in Teacher Mode
- Connect the score to the emoji output

---

### Topic 2: Natural Language Processing Basics (10 minutes)

**What is NLP?**
- Natural Language Processing is how computers understand human language
- It's a bridge between human communication and computer logic

**Key Concepts:**
- **Text as Numbers**: Computers can't directly understand words, so we convert them to numbers
- **Pattern Recognition**: Computers look for patterns in word usage
- **Context Awareness**: Understanding that word order matters

**Simple Analogy:**
- Imagine a recipe book: the computer reads the "recipe" (sentence), identifies "ingredients" (words), and follows "instructions" (algorithms) to produce a result (sentiment score)

**In Our App:**
- TextBlob library handles the NLP behind the scenes
- Students see the input (text) and output (emoji), but the magic happens in between

---

### Topic 3: Threshold-Based Decision Making (10 minutes)

**What is a Threshold?**
- A threshold is a cutoff point that helps make decisions
- Like a score cutoff for a grade: 90+ = A, 80-89 = B, etc.

**In Our App:**
- Polarity score > 0.1 → 😀 (Happy)
- Polarity score < -0.1 → 😞 (Sad)
- Everything else → 😐 (Neutral)

**Why These Thresholds?**
- 0.1 is small enough to catch slightly positive feelings
- But not so small that neutral statements become positive
- Balance between sensitivity and accuracy

**Discussion Questions:**
- What happens if we set the threshold too high? (Fewer happy results)
- What happens if we set it too low? (Everything becomes happy)
- Why is finding the right balance important?

**Activity:**
- Show Teacher Mode and have students guess which threshold will be used
- Try different sentences and observe the scores

---

### Topic 4: Web Application Development (10 minutes)

**What is Streamlit?**
- A Python library that makes it easy to build web apps
- No need to learn HTML, CSS, or JavaScript
- Perfect for beginners to create interactive tools

**Our App Structure:**
- **Input**: Text box where users type sentences
- **Processing**: Python code analyzes the text
- **Output**: Emoji and explanation displayed on screen

**Key Features Students See:**
- User interface (text box, button)
- Real-time feedback
- Interactive experience

**Why This Matters:**
- Shows that programming can create useful, visible tools
- Demonstrates the connection between code and user experience
- Makes abstract concepts (sentiment analysis) tangible

---

### Topic 5: Safety in Technology (5 minutes)

**Why Safety Filters?**
- Keep content appropriate for the age group
- Prevent misuse of the tool
- Teach responsible technology use

**How Our App Handles Safety:**
1. Checks for inappropriate words
2. Detects patterns that might indicate abuse (excessive punctuation)
3. Provides neutral response when inappropriate content detected

**Discussion Points:**
- Why can't we trust users to always provide appropriate content?
- How do real-world platforms (like social media) handle this?
- What happens if safety filters aren't used?

**Key Takeaway:**
- Technology should be designed with safety in mind
- Filters help protect users, especially young users
- This is part of being a responsible developer

---

## Activity Explanation

### Main Activity: Interactive Sentiment Analysis Exploration (25 minutes)

**Setup (5 minutes):**
- Open the Mood2Emoji app
- Show students how to access it
- Demonstrate basic usage

**Guided Exploration (15 minutes):**
Students work in pairs or small groups to:
1. **Test Positive Sentences**
   - "I love my friends!"
   - "Today is amazing!"
   - "Coding is fun!"
   - Predict the emoji, then verify

2. **Test Negative Sentences**
   - "I'm feeling sad."
   - "This is frustrating."
   - "I don't like homework."
   - Observe the patterns

3. **Test Neutral Sentences**
   - "The sky is blue."
   - "I have three pets."
   - "Today is Monday."
   - Understand what "neutral" means in sentiment analysis

4. **Test Edge Cases**
   - Try sarcasm: "Oh great, more homework!"
   - Try mixed emotions: "I'm sad but also grateful."
   - Try short sentences: "OK"
   - Discuss why these might be challenging

5. **Explore Teacher Mode**
   - Turn on Teacher Mode
   - Observe the polarity and subjectivity scores
   - Make connections between scores and emoji output

**Discussion and Reflection (5 minutes):**
- What patterns did you notice?
- When did the app get it right? Wrong?
- Why might sentiment analysis be difficult sometimes?
- How could we improve it?

### Extension Activity (if time permits):
- Have students create their own test sentences
- Challenge: Can you trick the app? (Shows limitations)
- Challenge: Can you create a sentence that perfectly matches an emoji?

---

## Learning Outcomes

### Knowledge Outcomes:
✅ Students understand that computers can analyze text emotions  
✅ Students know what sentiment analysis is and where it's used  
✅ Students can explain how numerical thresholds work  
✅ Students recognize the importance of safety in technology  

### Skills Outcomes:
✅ Students can use a web application to analyze text sentiment  
✅ Students can predict and verify sentiment analysis results  
✅ Students can identify patterns in sentiment scores  
✅ Students can discuss technology limitations critically  

### Attitude Outcomes:
✅ Students appreciate that AI tools are not perfect  
✅ Students value safety considerations in technology  
✅ Students see coding as a way to create useful tools  
✅ Students develop curiosity about how technology works  

---

## Assessment Strategies

### Formative Assessment (During Lesson):
- **Observation**: Watch how students interact with the app
- **Questioning**: Ask students to predict outcomes before analyzing
- **Discussion**: Listen to their explanations of patterns
- **Think-Pair-Share**: Have students explain concepts to each other

### Summative Assessment (End of Lesson):
- **Exit Ticket Questions**:
  1. In one sentence, what does sentiment analysis do?
  2. Give an example of when sentiment analysis might be wrong
  3. Why do we need safety filters in our app?

### Success Criteria:
- Students can correctly identify sentiment of simple sentences
- Students understand that AI has limitations
- Students can explain basic concepts in their own words

---

## Materials Needed

### Technology:
- Computers/tablets with internet access (one per student or pair)
- Access to the Mood2Emoji app (local or deployed)
- Projector/screen for teacher demonstrations

### Handouts (Optional):
- Quick reference guide for the app
- Activity worksheet with sample sentences
- Exit ticket questions

### Preparation:
- Test the app before class
- Have example sentences ready
- Prepare to discuss edge cases

---

## Differentiation Strategies

### For Struggling Students:
- Provide sentence starters for testing
- Pair with stronger students
- Focus on observing patterns rather than technical details
- Use simpler vocabulary when explaining concepts

### For Advanced Students:
- Challenge them to think about improvements
- Discuss more complex NLP concepts
- Explore the code structure (if comfortable)
- Research real-world sentiment analysis applications

### For Different Learning Styles:
- **Visual**: Use Teacher Mode diagrams extensively
- **Kinesthetic**: Have students physically act out the sentiment
- **Auditory**: Use group discussions and verbal explanations
- **Reading/Writing**: Provide written explanations and note-taking opportunities

---

## Common Questions and Answers

**Q: Why does "I'm not sad" sometimes show as negative?**  
A: The word "sad" has a negative score, and the computer might not fully understand the negation. This shows a limitation of simple sentiment analysis.

**Q: Can this app learn from its mistakes?**  
A: No, our simple app uses fixed rules. More advanced AI systems can learn, but that requires more complex programming.

**Q: Is this real AI?**  
A: Yes! Sentiment analysis is a real application of AI, though our version is simplified. Real-world systems are more sophisticated.

**Q: Could we add more emojis?**  
A: Absolutely! That would involve adjusting the thresholds and adding more categories (like excited, angry, etc.).

**Q: Why do we need Teacher Mode?**  
A: Teacher Mode helps you understand what's happening behind the scenes. It's like opening the hood of a car to see how the engine works!

---

## Extension Ideas

### For Future Lessons:
1. **Build Your Own Version**: Students modify the code to add more emojis
2. **Compare Different Sentences**: Analyze song lyrics, book quotes, or social media posts
3. **Improve the Safety Filter**: Students suggest and implement new safety rules
4. **Real-World Research**: Students find examples of sentiment analysis in daily life
5. **Debate Activity**: Discuss pros and cons of automated sentiment analysis

### Cross-Curricular Connections:
- **Language Arts**: Analyze emotional tone in literature
- **Social Studies**: Study how sentiment analysis is used in social media
- **Math**: Explore probability and statistics in sentiment scores
- **Psychology**: Connect to emotion recognition and expression

---

## Reflection and Follow-Up

### Teacher Reflection:
- What worked well?
- Where did students struggle?
- What would you change next time?
- Did students achieve the learning objectives?

### Student Reflection:
- What was the most interesting part?
- What surprised you?
- What would you like to learn more about?
- How could this technology be improved?

### Next Steps:
- Connect to next lesson on AI/ML basics
- Assign research project on sentiment analysis applications
- Encourage students to explore Streamlit tutorials
- Discuss career paths in NLP and AI

---

## Conclusion

This lesson introduces students to the exciting world of natural language processing and sentiment analysis through hands-on experience. By the end of the 60 minutes, students should have a basic understanding of how computers can process human emotions in text, recognize both the power and limitations of such tools, and appreciate the importance of safety in technology design.

The Mood2Emoji app serves as a tangible, interactive demonstration of abstract AI concepts, making them accessible and engaging for students aged 12-16. Through exploration, discussion, and critical thinking, students develop both technical understanding and digital literacy skills that will serve them well in an increasingly AI-driven world.

---

**Lesson Plan Created For:** Curriculum Developer Intern Assignment  
**Author Notes:** This lesson plan is designed to be flexible and adaptable. Feel free to adjust timing and activities based on your students' needs and interests.

