import os
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

# -------------------------------
# Konfigurasi Halaman
# -------------------------------
st.set_page_config(page_title="ChatBot Kesehatan", page_icon="🩺", layout="centered")

# -------------------------------
# Styling Tema Hijau (Health Theme)
# -------------------------------
st.markdown("""
    <style>
    body {
        background-color: #E8F5E9;
        color: #1B5E20;
    }
    .main {
        background-color: #FFFFFF;
        border-radius: 15px;
        padding: 25px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border: 2px solid #A5D6A7;
    }
    h1 {
        text-align: center;
        color: #2E7D32;
    }
    .chat-bubble {
        padding: 12px 18px;
        border-radius: 15px;
        margin-bottom: 12px;
        width: fit-content;
        max-width: 80%;
        line-height: 1.5;
        font-size: 16px;
    }
    .user-bubble {
        background-color: #C8E6C9;
        color: #1B5E20;
        align-self: flex-end;
    }
    .ai-bubble {
        background-color: #A5D6A7;
        color: #1B5E20;
        align-self: flex-start;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------
# Judul & Deskripsi
# -------------------------------
st.title("🩺 ChatBot Kesehatan")
st.caption("Asisten digital untuk memberi saran seputar gaya hidup dan kesehatan umum 💚")

# -------------------------------
# Input API Key
# -------------------------------
if "GOOGLE_API_KEY" not in st.session_state:
    st.session_state["GOOGLE_API_KEY"] = ""

if not st.session_state["GOOGLE_API_KEY"]:
    st.info("🔑 Masukkan Google API Key kamu untuk memulai.")
    api_key = st.text_input("Google API Key", type="password", placeholder="Masukkan API Key kamu di sini...")
    if st.button("Simpan & Mulai 🌿"):
        st.session_state["GOOGLE_API_KEY"] = api_key
        os.environ["GOOGLE_API_KEY"] = api_key
        st.success("✅ API Key tersimpan! Sekarang kamu bisa ngobrol dengan ChatBot Kesehatan.")
        st.rerun()
    st.stop()

# -------------------------------
# Load Model & Session State
# -------------------------------
if "llm" not in st.session_state:
    st.session_state["llm"] = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

llm = st.session_state["llm"]
chat_history = st.session_state["chat_history"]

# -------------------------------
# Display Chat History
# -------------------------------
for msg in chat_history:
    if isinstance(msg, HumanMessage):
        st.markdown(f'<div class="chat-bubble user-bubble">{msg.content}</div>', unsafe_allow_html=True)
    elif isinstance(msg, AIMessage):
        st.markdown(f'<div class="chat-bubble ai-bubble">{msg.content}</div>', unsafe_allow_html=True)

# -------------------------------
# Input Pengguna
# -------------------------------
user_input = st.chat_input("Tanya seputar kesehatan kamu 🌱...")
if user_input:
    chat_history.append(HumanMessage(content=user_input))
    st.markdown(f'<div class="chat-bubble user-bubble">{user_input}</div>', unsafe_allow_html=True)

    with st.spinner("🩺 ChatBot sedang menyiapkan saran..."):
        # Tambahkan konteks agar AI fokus pada topik kesehatan umum
        system_prompt = (
            "Kamu adalah ChatBot kesehatan yang ramah dan profesional. "
            "Berikan saran ringan seputar gaya hidup sehat, nutrisi, olahraga, dan kesehatan umum. "
            "Jangan memberi diagnosis medis. Selalu sarankan untuk berkonsultasi ke dokter jika perlu."
        )
        response = llm.invoke([
            HumanMessage(content=system_prompt),
            *chat_history
        ])

    chat_history.append(AIMessage(content=response.content))
    st.markdown(f'<div class="chat-bubble ai-bubble">{response.content}</div>', unsafe_allow_html=True)
