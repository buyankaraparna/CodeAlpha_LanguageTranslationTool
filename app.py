import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translator", page_icon="🌐")

st.title("🌐 Language Translation Tool")
st.write("Translate text between languages instantly.")

# Supported languages (name shown to user -> language code used by translator)
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Arabic": "ar",
    "Russian": "ru",
    "Portuguese": "pt",
}

# Input text box
input_text = st.text_area("Enter text to translate:", height=150)

col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Source language", options=list(languages.keys()), index=0)
with col2:
    target_lang = st.selectbox("Target language", options=list(languages.keys()), index=1)

# Translate button
if st.button("Translate"):
    if input_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        try:
            source_code = languages[source_lang]
            target_code = languages[target_lang]
            translated = GoogleTranslator(source=source_code, target=target_code).translate(input_text)

            st.subheader("Translated Text:")
            st.success(translated)
        except Exception as e:
            st.error(f"Something went wrong: {e}")