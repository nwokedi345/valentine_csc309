import streamlit as st
import speech_recognition as sr
from gtts import gTTS
from pydub import AudioSegment
import io

# --- 1. PAGE CONFIG & DARK THEME ---
st.set_page_config(page_title="VoiceProcessor Pro", page_icon="🎙️", layout="wide")

# Custom CSS for a totally different Look: Dark Mode + Emerald Green
st.markdown("""
    <style>
    /* Dark Background */
    .stApp {
        background-color: #0E1117;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #161B22;
        border-right: 1px solid #30363D;
    }

    /* Professional Header */
    .header-box {
        background: #161B22;
        padding: 2rem;
        border-radius: 15px;
        border-left: 5px solid #00C853;
        margin-bottom: 2rem;
    }

    .main-title {
        color: #F0F6FC;
        font-family: 'Courier New', Courier, monospace;
        font-size: 2.5rem;
        margin: 0;
    }

    /* Sharp Industrial Text Area */
    .stTextArea textarea {
        background-color: #0D1117 !important;
        color: #00C853 !important;
        border: 1px solid #30363D !important;
        border-radius: 5px !important;
        font-family: 'Consolas', monospace !important;
        padding: 15px !important;
    }

    /* Rectangular Neon Buttons */
    div.stButton > button {
        background-color: transparent !important;
        color: #00C853 !important;
        border: 2px solid #00C853 !important;
        border-radius: 0px !important; /* Sharp corners instead of curvy */
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 2px;
        height: 3rem;
        transition: 0.4s;
    }

    div.stButton > button:hover {
        background-color: #00C853 !important;
        color: #0E1117 !important;
        box-shadow: 0 0 15px #00C853;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. LOGIC & STATE ---
if "content_memory" not in st.session_state:
    st.session_state.content_memory = ""

# --- 3. SIDEBAR LAYOUT (Different UX Position) ---
with st.sidebar:
    st.image("https://img.icons8.com/nolan/96/microphone.png")
    st.title("Control Panel")
    
    lang_map = {"ENG": "en-US", "FRA": "fr-FR", "IGB": "ig-NG"}
    tts_map = {"ENG": "en", "FRA": "fr", "IGB": "ig"}
    
    active_lang = st.radio("Language Engine", list(lang_map.keys()))
    st.markdown("---")
    st.info("System: Online\nEngine: Google Speech Cloud")

# --- 4. MAIN CONTENT ---
st.markdown(f"""
    <div class="header-box">
        <h1 class="main-title">SPEECH TO TEXT - TASK 16</h1>
        <p style="color: #8B949E;">USER: Orji Valentine Oluebube | MATRIC: 20231398292</p>
    </div>
    """, unsafe_allow_html=True)

col_input, col_output = st.columns([1, 2])

with col_input:
    st.subheader("Capture Audio")
    raw_input = st.audio_input("Initialize Input")
    
    if raw_input:
        try:
            with st.spinner("Decoding..."):
                # Transcode
                audio = AudioSegment.from_file(raw_input)
                wav_io = io.BytesIO()
                audio.export(wav_io, format="wav")
                wav_io.seek(0)
                
                r = sr.Recognizer()
                with sr.AudioFile(wav_io) as source:
                    data = r.record(source)
                    text_blob = r.recognize_google(data, language=lang_map[active_lang])
                    st.session_state.content_memory += f" {text_blob}"
                    st.success("Buffer Updated.")
        except Exception as e:
            st.error("Signal Lost. Retry.")

with col_output:
    st.subheader("Data Output")
    st.session_state.content_memory = st.text_area("Console", value=st.session_state.content_memory, height=400)

    # Horizontal Action Bar
    btn_col1, btn_col2, btn_col3 = st.columns(3)
    
    with btn_col1:
        if st.button("🔊 Playback"):
            if st.session_state.content_memory:
                tts = gTTS(text=st.session_state.content_memory, lang=tts_map[active_lang])
                audio_out = io.BytesIO()
                tts.write_to_fp(audio_out)
                st.audio(audio_out, format="audio/mp3", autoplay=True)
    
    with btn_col2:
        if st.button("❌ Reset"):
            st.session_state.content_memory = ""
            st.rerun()
            
    with btn_col3:
        st.download_button("💾 Export", st.session_state.content_memory, file_name="output.txt")
