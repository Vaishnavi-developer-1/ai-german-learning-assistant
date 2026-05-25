import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import random
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="German Learning Assistant",
    page_icon="🇩🇪",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    font-family: 'Segoe UI', sans-serif;
}

/* TITLE */
.main-title {
    text-align: center;
    font-size: 55px;
    font-weight: bold;
    color: #6d28d9;
    animation: fadeIn 1.5s ease;
}

/* SUBTITLE */
.sub-title {
    text-align: center;
    font-size: 22px;
    color: #4b5563;
    margin-bottom: 30px;
    animation: fadeIn 2s ease;
}

/* CARD DESIGN */
.card {
    background: rgba(255,255,255,0.75);
    backdrop-filter: blur(10px);
    border-radius: 25px;
    padding: 30px;
    margin-top: 20px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.12);
    transition: all 0.4s ease;
    animation: slideUp 1s ease;
}

/* CARD HOVER */
.card:hover {
    transform: translateY(-10px) scale(1.02);
    box-shadow: 0px 15px 40px rgba(109,40,217,0.25);
}

/* BUTTON STYLE */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #7c3aed, #9333ea);
    color: white;
    font-size: 18px;
    font-weight: bold;
    padding: 12px;
    border-radius: 15px;
    border: none;
    transition: all 0.3s ease;
}

/* BUTTON HOVER */
.stButton > button:hover {
    transform: scale(1.05);
    background: linear-gradient(90deg, #6d28d9, #7e22ce);
    box-shadow: 0px 8px 20px rgba(124,58,237,0.4);
}

/* INPUT BOX */
.stTextInput input {
    border-radius: 15px;
    border: 2px solid #c4b5fd;
    padding: 10px;
}

/* RADIO BUTTON */
.stRadio > div {
    background-color: rgba(255,255,255,0.5);
    padding: 10px;
    border-radius: 15px;
}

/* ANIMATIONS */
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}
@keyframes slideUp {
    from { transform: translateY(40px); opacity: 0; }
    to { transform: translateY(0px); opacity: 1; }
}

/* FOOTER */
.footer {
    text-align: center;
    margin-top: 40px;
    color: #6b7280;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<h1 class='main-title'>German Learning Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Learn German with AI, Quizzes & Smart Translation 🚀</p>", unsafe_allow_html=True)

# ---------------- WORD OF THE DAY ----------------

st.header("📚 German Word of the Day")

words = [
    {"german": "Hallo", "english": "Hello"},
    {"german": "Danke", "english": "Thank You"},
    {"german": "Bitte", "english": "Please"},
    {"german": "Freund", "english": "Friend"},
    {"german": "Tschüss", "english": "Bye"},
    {"german": "Liebe", "english": "Love"},
    {"german": "Gute Nacht", "english": "Good night"},
    {"german": "Ja", "english": "Yes"},
    {"german": "Schönen Tag noch", "english": "Have a nice day"},
    {"german": "Guten Tag", "english": "Good afternoon"},
    {"german": "Guten Morgen", "english": "Good morning"},
    {"german": "Wie geht’s dir?", "english": "How are you?"},
    {"german": "Nein", "english": "No"},
    {"german": "Haus", "english": "House"},
    {"german": "Buch", "english": "Book"},
    {"german": "Auto", "english": "Car"},
    {"german": "Mutter", "english": "Mother"},
    {"german": "Vater", "english": "Father"},
    {"german": "Kind", "english": "Child"},
    {"german": "Rot", "english": "Red"},
    {"german": "Blau", "english": "Blue"},
    {"german": "Grün", "english": "Green"},
    {"german": "Gelb", "english": "Yellow"}
]

word = random.choice(words)
st.success(f"🇩🇪 {word['german']}")
st.info(f"🇬🇧 Meaning: {word['english']}")

# Pronunciation button
if st.button("🔊 Pronounce Word"):
    tts = gTTS(word['german'], lang='de')
    tts.save("word.mp3")
    st.audio("word.mp3")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- TRANSLATOR ----------------

st.header("🌍 English → German Translator")

user_text = st.text_input("Enter English Text")
if st.button("Translate"):
    if user_text.strip() != "":
        try:
            translated = GoogleTranslator(source='english', target='german').translate(user_text)
            st.success(f"🇩🇪 Translation: {translated}")
            # Pronunciation for translated text
            tts = gTTS(translated, lang='de')
            tts.save("translation.mp3")
            st.audio("translation.mp3")
        except:
            st.error("Translation Failed")
    else:
        st.warning("Please enter text")
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- QUIZ ----------------

st.header("🧠 German Quiz")

quiz_questions = [
    {"question": "What is 'Danke' in English?", "options": ["Bye", "Thanks", "Please"], "answer": "Thanks"},
    {"question": "What is 'Hallo' in English?", "options": ["Hello", "Friend", "Morning"], "answer": "Hello"},
    {"question": "What is 'Bitte' in English?", "options": ["Please", "Sorry", "Night"], "answer": "Please"},
    {"question": "What is 'Tschüss' in English?", "options": ["Bye", "Love", "Morning"], "answer": "Bye"},
    {"question": "What is 'Liebe' in English?", "options": ["Love", "Friend", "Book"], "answer": "Love"},
    {"question": "What is 'Guten Morgen' in English?", "options": ["Good night", "Good morning", "Good afternoon"], "answer": "Good morning"},
    {"question": "What is 'Gute Nacht' in English?", "options": ["Good night", "Good day", "Goodbye"], "answer": "Good night"},
    {"question": "What is 'Ja' in English?", "options": ["No", "Yes", "Please"], "answer": "Yes"},
    {"question": "What is 'Nein' in English?", "options": ["Yes", "No", "Hello"], "answer": "No"},
    {"question": "What is 'Wie geht’s dir?' in English?", "options": ["How are you?", "Where are you?", "What is your name?"], "answer": "How are you?"}
]

quiz = random.choice(quiz_questions)
st.subheader(quiz["question"])
selected = st.radio("Choose the correct answer:", quiz["options"])
if st.button("Submit Quiz"):
    if selected == quiz["answer"]:
        st.balloons()
        st.success("✅ Correct Answer!")
    else:
        st.error(f"❌ Wrong Answer! Correct Answer: {quiz['answer']}")
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- AI PRACTICE MODE ----------------

st.header("🤖 AI Practice Mode")

practice_text = st.text_input("Type a sentence in German")
if st.button("Check Sentence"):
    if practice_text.strip() != "":
        translated = GoogleTranslator(source='german', target='english').translate(practice_text)
        st.success(f"🇬🇧 Translation: {translated}")
        st.info("✅ Great job! Keep practicing.")
    else:
        st.warning("Please enter a German sentence.")