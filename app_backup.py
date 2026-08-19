import streamlit as st
import requests


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="AI Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)


# ---------------------------------------------------------
# LANGUAGE DATA
# ---------------------------------------------------------

LANGUAGES = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Bengali": "bn",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh"
}


# ---------------------------------------------------------
# TRANSLATION FUNCTION
# ---------------------------------------------------------

def translate_text(text, source_language, target_language):

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source_language}|{target_language}"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            return None, "Translation service is currently unavailable."

        data = response.json()

        translated_text = data.get("responseData", {}).get(
            "translatedText"
        )

        if translated_text:
            return translated_text, None

        return None, "Unable to translate the provided text."

    except requests.exceptions.Timeout:
        return None, "The translation request timed out."

    except requests.exceptions.RequestException:
        return None, "Unable to connect to the translation service."

    except Exception:
        return None, "An unexpected error occurred."


# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 17px;
        margin-bottom: 30px;
    }

    .result-box {
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #cccccc;
        margin-top: 15px;
        font-size: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

st.markdown(
    '<div class="main-title">🌐 AI Language Translation Tool</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Translate text between multiple languages using an online translation API.</div>',
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# LANGUAGE SELECTION
# ---------------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    source_language_name = st.selectbox(
        "🔤 Source Language",
        list(LANGUAGES.keys()),
        index=0
    )

with col2:

    target_language_name = st.selectbox(
        "🌍 Target Language",
        list(LANGUAGES.keys()),
        index=1
    )


source_language = LANGUAGES[source_language_name]
target_language = LANGUAGES[target_language_name]


# ---------------------------------------------------------
# TEXT INPUT
# ---------------------------------------------------------

st.subheader("✍️ Enter Text")

text_input = st.text_area(
    "Type or paste the text you want to translate:",
    height=180,
    placeholder="Example: Hello, how are you?"
)


# ---------------------------------------------------------
# TRANSLATE BUTTON
# ---------------------------------------------------------

if st.button(
    "🔄 Translate",
    use_container_width=True,
    type="primary"
):

    if not text_input.strip():

        st.warning("⚠️ Please enter some text to translate.")

    elif source_language == target_language:

        st.info(
            "ℹ️ Source and target languages are the same."
        )

        st.session_state["translation"] = text_input

    else:

        with st.spinner("Translating..."):

            translated_text, error = translate_text(
                text_input,
                source_language,
                target_language
            )

        if error:

            st.error(f"❌ {error}")

        else:

            st.session_state["translation"] = translated_text

            st.success("✅ Translation completed successfully!")


# ---------------------------------------------------------
# TRANSLATION RESULT
# ---------------------------------------------------------

if "translation" in st.session_state:

    st.subheader("📝 Translated Text")

    st.markdown(
        f"""
        <div class="result-box">
        {st.session_state["translation"]}
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------------------------------------------------
# CLEAR BUTTON
# ---------------------------------------------------------

if st.button(
    "🗑️ Clear",
    use_container_width=True,
    key="clear_translation"
):

    st.session_state.pop("translation", None)

    st.rerun()


# ---------------------------------------------------------
# PROJECT INFORMATION
# ---------------------------------------------------------

st.divider()

st.markdown(
    """
    ### 📌 Project Information

    **Project:** CodeAlpha Language Translation Tool

    **Technology:** Python + Streamlit

    **Translation Method:** Translation API

    **Supported Languages:** Multiple languages

    **Purpose:** Provide a simple and user-friendly interface
    for translating text between different languages.
    """
)