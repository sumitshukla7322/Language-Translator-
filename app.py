import streamlit as st
from translator import translate_text
from languages import language_names, languages
from speech import text_to_speech

st.set_page_config(page_title="AI Language Translator", page_icon="🌍")

st.title("🌍 AI Language Translator")
st.write("Translate text into more than 100 languages.")

text = st.text_area("Enter Text")

source_name = st.selectbox(
    "Source Language",
    language_names,
    index=language_names.index("english")
)

target_name = st.selectbox(
    "Target Language",
    language_names,
    index=language_names.index("hindi")
)

col1, col2 = st.columns(2)

with col1:
    translate = st.button("Translate")

with col2:
    swap = st.button("Swap")

if swap:
    source_name, target_name = target_name, source_name

if translate:
    source = languages[source_name]
    target = languages[target_name]

    translated = translate_text(text, source, target)

    st.subheader("Translated Text")

    st.success(translated)

    st.code(translated)

    audio = text_to_speech(translated)

    st.audio(audio)

    st.download_button(
        "Download Translation",
        translated,
        file_name="translation.txt"
    )