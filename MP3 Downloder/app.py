import yt_dlp
import os
import streamlit as st

SAVE_PATH = r"E:\songs\Tappe"

# create folder if it doesn't exist
os.makedirs(SAVE_PATH, exist_ok=True)

st.set_page_config(page_title="YouTube MP3 Downloader", page_icon="🎵")

st.title("🎵 YouTube MP3 Downloader")
st.write("Paste a YouTube video link below and download it as MP3.")

url = st.text_input("YouTube Video Link")

def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio[ext=m4a]/bestaudio',
        'outtmpl': os.path.join(SAVE_PATH, '%(title)s.%(ext)s'),
        'noplaylist': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        title = info.get("title", "audio")

        mp3_path = os.path.join(SAVE_PATH, f"{title}.mp3")
        m4a_path = os.path.join(SAVE_PATH, f"{title}.m4a")

        # ✅ STOP if file already exists in ANY form
        if os.path.exists(mp3_path) or os.path.exists(m4a_path):
            raise FileExistsError("Audio file already exists")

        # ✅ Download only if clean
        ydl.download([url])

    # ✅ Convert m4a → mp3
    if os.path.exists(m4a_path):
        os.rename(m4a_path, mp3_path)



if st.button("⬇️ Download MP3"):
    if not url:
        st.error("Please enter a YouTube video link")
    else:
        try:
            with st.spinner("Downloading... please wait"):
                download_audio(url)
            st.success(f"Downloaded successfully to: {SAVE_PATH}")

        except FileExistsError:
            st.warning("⚠️ This audio file already exists. Download skipped.")

        except Exception as e:
            st.error(str(e))


st.markdown("---")
st.caption("Powered by yt-dlp | Streamlit Frontend")
