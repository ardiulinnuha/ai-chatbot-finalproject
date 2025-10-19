
import os
import time
import streamlit as st
from dotenv import load_dotenv

st.set_page_config(page_title="AI Chatbot Final Project", page_icon="🤖", layout="centered")
st.title("🤖 AI Chatbot Final Project")
st.caption("Streamlit + Gemini API | Media Interaktif Final Project")

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

try:
    import google.generativeai as genai
except Exception as e:
    st.error("Paket 'google-generativeai' belum terpasang. Jalankan: `pip install -r requirements.txt`")
    st.stop()

if not GEMINI_API_KEY:
    with st.sidebar:
        st.error("GEMINI_API_KEY belum di-set. Buat file `.env` di root proyek berisi:\n\nGEMINI_API_KEY=isi_api_key_mu")
    st.warning("Tidak ada API key. Masukkan kunci di file `.env`, lalu refresh halaman ini.")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)

st.sidebar.header("⚙️ Konfigurasi")
model_name = st.sidebar.selectbox("Model", ["gemini-1.5-flash", "gemini-1.5-pro"], index=0)
temperature = st.sidebar.slider("temperature", 0.0, 1.5, 0.8, 0.1,
                                help="Semakin tinggi, semakin kreatif/acak.")
max_output_tokens = st.sidebar.slider("max_output_tokens", 64, 2048, 512, 32)
memory_on = st.sidebar.checkbox("Aktifkan memory percakapan", value=True)
if st.sidebar.button("🔁 Reset chat"):
    st.session_state.clear()
    st.experimental_rerun()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content":
         "Kamu adalah asisten edukatif yang menjawab dengan bahasa Indonesia yang jelas dan singkat. "
         "Jika diminta membuat kuis, berikan 5 soal pilihan ganda + kunci jawab."}
    ]

for m in st.session_state.messages:
    if m["role"] == "user":
        with st.chat_message("user"):
            st.markdown(m["content"])
    elif m["role"] == "assistant":
        with st.chat_message("assistant"):
            st.markdown(m["content"])

def ask_gemini(history, user_text):
    model = genai.GenerativeModel(model_name)
    conv = []
    for msg in history:
        role = "user" if msg["role"] == "user" else "model" if msg["role"] == "assistant" else "user"
        conv.append({"role": role, "parts": [msg["content"]]})
    conv.append({"role": "user", "parts": [user_text]})
    resp = model.generate_content(
        conv,
        generation_config={
            "temperature": float(temperature),
            "max_output_tokens": int(max_output_tokens),
        }
    )
    return resp.text

prompt = st.chat_input("Tulis pesan…")
if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    if memory_on:
        st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Berpikir…"):
            try:
                history = st.session_state.messages if memory_on else [st.session_state.messages[0]]
                answer = ask_gemini(history, prompt)
            except Exception as e:
                st.error(f"Error dari API: {e}")
                st.stop()
            st.markdown(answer)
    if memory_on:
        st.session_state.messages.append({"role": "assistant", "content": answer})

st.divider()
st.subheader("📄 Export Transcript")
if st.button("Export ke TXT"):
    lines = []
    for m in st.session_state.messages:
        if m["role"] in ("user", "assistant"):
            lines.append(f"{m['role'].upper()}: {m['content']}\n")
    content = "".join(lines)
    st.download_button("Download transcript.txt", data=content,
                       file_name=f"chat_{int(time.time())}.txt", mime="text/plain")
st.caption("Tip: turunkan temperature untuk jawaban yang lebih konsisten.")
