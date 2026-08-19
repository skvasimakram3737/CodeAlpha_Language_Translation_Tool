import streamlit as st
import requests
import html


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Language Translation Tool",
    page_icon="🌐",
    layout="wide"
)


# =========================================================
# LANGUAGE LIST
# =========================================================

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

LANGUAGE_NAMES = list(LANGUAGES.keys())


# =========================================================
# INITIALIZE SESSION STATE
# =========================================================

if "source_box" not in st.session_state:
    st.session_state.source_box = "English"

if "target_box" not in st.session_state:
    st.session_state.target_box = "Telugu"

if "translation" not in st.session_state:
    st.session_state.translation = ""

if "input_text" not in st.session_state:
    st.session_state.input_text = ""


# =========================================================
# SWAP FUNCTION
# =========================================================

def swap_languages():

    current_source = st.session_state.source_box
    current_target = st.session_state.target_box

    # Directly swap the selectbox values
    st.session_state.source_box = current_target
    st.session_state.target_box = current_source

    # Clear old translation because direction changed
    st.session_state.translation = ""


# =========================================================
# CLEAR FUNCTION
# =========================================================

def clear_translation():

    st.session_state.input_text = ""
    st.session_state.translation = ""


# =========================================================
# TRANSLATION FUNCTION
# =========================================================

def translate_text(text, source_language, target_language):

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source_language}|{target_language}"
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        if response.status_code != 200:
            return None, "Translation service is currently unavailable."

        data = response.json()

        translated_text = (
            data
            .get("responseData", {})
            .get("translatedText")
        )

        if translated_text:
            return translated_text, None

        return None, "Unable to generate the translation."

    except requests.exceptions.Timeout:

        return None, "The translation request timed out."

    except requests.exceptions.RequestException:

        return None, "Unable to connect to the translation service."

    except Exception as error:

        return None, f"Unexpected error: {error}"


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-top: 10px;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .result-card {
        border: 1px solid rgba(128, 128, 128, 0.6);
        border-radius: 12px;
        padding: 20px;
        min-height: 120px;
        font-size: 20px;
        line-height: 1.6;
    }

    .footer {
        text-align: center;
        margin-top: 40px;
        padding: 20px;
        font-size: 14px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">'
    '🌐 AI Language Translation Tool'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Translate text between multiple languages quickly and easily.'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# LANGUAGE SELECTION
# =========================================================

st.markdown("### 🌍 Select Languages")

language_col1, language_col2, language_col3 = st.columns(
    [5, 1, 5]
)


# =========================================================
# SOURCE LANGUAGE
# =========================================================

with language_col1:

    st.selectbox(
        "🔤 From",
        LANGUAGE_NAMES,
        key="source_box"
    )


# =========================================================
# SWAP BUTTON
# =========================================================

with language_col2:

    st.write("")
    st.write("")

    st.button(
        "🔄",
        use_container_width=True,
        key="swap_button",
        on_click=swap_languages
    )


# =========================================================
# TARGET LANGUAGE
# =========================================================

with language_col3:

    st.selectbox(
        "🌍 To",
        LANGUAGE_NAMES,
        key="target_box"
    )


# =========================================================
# GET CURRENT LANGUAGE VALUES
# =========================================================

source_language_name = st.session_state.source_box
target_language_name = st.session_state.target_box

source_language_code = LANGUAGES[source_language_name]
target_language_code = LANGUAGES[target_language_name]


# =========================================================
# TRANSLATION SECTION
# =========================================================

st.markdown("### ✍️ Translation")

input_col, output_col = st.columns(2)


# =========================================================
# INPUT AREA
# =========================================================

with input_col:

    st.markdown(
        f"**{source_language_name} — Original Text**"
    )

    st.text_area(
        "Enter your text",
        height=220,
        placeholder="Type or paste your text here...",
        label_visibility="collapsed",
        key="input_text"
    )

    st.caption(
        f"Characters: {len(st.session_state.input_text)}"
    )


# =========================================================
# OUTPUT AREA
# =========================================================

with output_col:

    st.markdown(
        f"**{target_language_name} — Translation**"
    )

    if st.session_state.translation:

        safe_translation = html.escape(
            st.session_state.translation
        )

        st.markdown(
            f'<div class="result-card">'
            f'{safe_translation}'
            f'</div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<div class="result-card">'
            'Your translation will appear here...'
            '</div>',
            unsafe_allow_html=True
        )


# =========================================================
# ACTION BUTTONS
# =========================================================

st.write("")

translate_col, clear_col = st.columns(2)


# =========================================================
# TRANSLATE BUTTON
# =========================================================

with translate_col:

    translate_clicked = st.button(
        "🚀 Translate",
        use_container_width=True,
        type="primary",
        key="translate_button"
    )


# =========================================================
# CLEAR BUTTON
# =========================================================

with clear_col:

    st.button(
        "🗑️ Clear",
        use_container_width=True,
        key="clear_button",
        on_click=clear_translation
    )


# =========================================================
# TRANSLATION PROCESS
# =========================================================

if translate_clicked:

    text = st.session_state.input_text.strip()

    if not text:

        st.warning(
            "⚠️ Please enter some text before translating."
        )

    elif source_language_code == target_language_code:

        st.session_state.translation = text

        st.info(
            "ℹ️ Source and target languages are the same."
        )

    else:

        with st.spinner("🌐 Translating your text..."):

            translated_text, error = translate_text(
                text,
                source_language_code,
                target_language_code
            )

        if error:

            st.error(
                f"❌ {error}"
            )

        else:

            st.session_state.translation = translated_text

            st.success(
                "✅ Translation completed successfully!"
            )

            st.rerun()


# =========================================================
# TRANSLATION RESULT
# =========================================================

if st.session_state.translation:

    st.divider()

    st.markdown("### 📋 Translation Result")

    st.write(
        f"**{source_language_name} → "
        f"{target_language_name}**"
    )

    st.code(
        st.session_state.translation,
        language=None
    )

    st.caption(
        "💡 Use the copy button in the box above "
        "to copy the translated text."
    )


# =========================================================
# FEATURES
# =========================================================

st.divider()

st.markdown("### ✨ Features")

feature1, feature2, feature3 = st.columns(3)


with feature1:

    st.markdown(
        """
        **🌍 Multiple Languages**

        Supports Indian and international
        languages for translation.
        """
    )


with feature2:

    st.markdown(
        """
        **⚡ Fast Translation**

        Uses an online translation API
        to provide quick results.
        """
    )


with feature3:

    st.markdown(
        """
        **🔄 Smart Language Swap**

        Quickly reverse the source and
        target languages with one click.
        """
    )


# =========================================================
# ABOUT PROJECT
# =========================================================

st.divider()

with st.expander("ℹ️ About this project"):

    st.write(
        """
        ### CodeAlpha Language Translation Tool

        This project is developed as part of the
        CodeAlpha Artificial Intelligence Internship.

        **Technologies Used**

        • Python
        • Streamlit
        • Requests
        • MyMemory Translation API

        **Main Features**

        • Multiple language support
        • Text translation
        • Language swapping
        • Clear translation
        • Translation result display
        • Error handling
        • User-friendly interface
        """
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        🤖 CodeAlpha AI Internship Project<br>
        Built with Python & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)