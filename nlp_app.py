import streamlit as st

# NLP Libraries
import nltk
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re
nltk.download('wordnet')

# Title and UI
st.title("NLP Sentiment Analyzer")
st.subheader("Enter text below to analyze sentiment")

# Input box
user_input = st.text_area("Enter your text here:")

# Analyze button
if st.button("Analyze"):
    text = user_input
    #Keeping only Text and digits
    text = re.sub(r"[^A-Za-z0-9]", " ", text)
    #Removes Whitespaces
    text = re.sub(r"\'s", " ", text)
    # Removing Links if any
    text = re.sub(r"http\S+", " link ", text)
    # Removes Punctuations and Numbers
    text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)
    # Splitting Text
    text = text.split()
    # Lemmatizer
    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
    text = " ".join(lemmatized_words)
    blob = TextBlob(text)
    result = blob.sentiment.polarity

    # Output results
    if result > 0:
        custom_emoji = ':blush:'
        st.success(f'Happy {custom_emoji}')
    elif result < 0:
        custom_emoji = ':disappointed:'
        st.warning(f'Sad {custom_emoji}')
    else:
        custom_emoji = ':confused:'
        st.info(f'Confused {custom_emoji}')

    st.success(f"Polarity Score is: {result}")
