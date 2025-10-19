# 🤖 AI Chatbot Final Project (Streamlit + Gemini)

Chatbot sederhana menggunakan **Streamlit** dan **Gemini API**.
Fitur: parameter kreatif (temperature, max_output_tokens), memory percakapan,
dan ekspor transcript.

## Menjalankan secara lokal
1. Python 3.10+
2. Install paket:
   ```bash
   pip install -r requirements.txt
   ```
3. Buat file `.env` di root project:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
4. Jalankan:
   ```bash
   streamlit run app.py
   ```

## Struktur
- `app.py` — aplikasi Streamlit
- `requirements.txt` — dependensi
- `.streamlit/config.toml` — tema
- `README.md` — dokumentasi
- `.env.example` — contoh env (jangan commit `.env` asli)
- `.gitignore` — mengabaikan `.env` dan environment lokal

## Screenshot
Tambahkan `screenshot1.png` (UI chat) dan `screenshot2.png` (sidebar).
