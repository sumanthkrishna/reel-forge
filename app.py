import streamlit as st
from pathlib import Path
from urllib.parse import urlsplit
import yt_dlp
import json
st.set_page_config(page_title="ReelForge")
st.title("ReelForge")
root=Path("library")
root.mkdir(exist_ok=True)
urls=st.text_area("Authorized video URLs, one per line")
mode=st.radio("Output",["Video","MP3","Metadata"])
consent=st.checkbox("I have permission to download and process this content")
if st.button("Process",disabled=not consent):
    for url in urls.splitlines()[:20]:
        url=url.strip()
        if not url: continue
        p=urlsplit(url)
        if p.scheme!="https" or p.hostname not in {"www.facebook.com","facebook.com","www.instagram.com","instagram.com","www.youtube.com","youtube.com","youtu.be"}:
            st.error("Unsupported URL"); continue
        opts={"outtmpl":str(root/"%(extractor)s-%(id)s.%(ext)s"),"noplaylist":True,"max_filesize":100*1024*1024,"socket_timeout":20,"writeinfojson":True,"writesubtitles":True,"restrictfilenames":True,"quiet":True,"download_archive":str(root/"archive.txt") if mode=="Video" else None}
        if mode=="MP3": opts.update(format="bestaudio",postprocessors=[{"key":"FFmpegExtractAudio","preferredcodec":"mp3"}])
        elif mode=="Video": opts["format"]="best[ext=mp4]/best"
        try:
            with yt_dlp.YoutubeDL(opts) as y:
                info=y.extract_info(url,download=mode!="Metadata")
                if info:
                    st.write(info.get("title",""))
                    if mode=="Metadata":
                        (root/(info["extractor"]+"-"+info["id"]+".metadata.json")).write_text(json.dumps(y.sanitize_info(info)),encoding="utf-8")
        except Exception as e: st.error(str(e))
for f in sorted(root.iterdir()):
    if f.is_file() and f.suffix in {".mp4",".webm",".mp3",".json",".vtt",".srt",".txt"} and f.stat().st_size<100*1024*1024:
        with st.expander(f.name):
            if f.suffix==".mp4": st.video(str(f))
            if f.suffix==".mp3": st.audio(str(f))
            st.download_button("Download",f.read_bytes(),file_name=f.name,key=str(f))

st.header("Extract and explore")
media=[f for f in root.iterdir() if f.is_file() and f.suffix in {".mp4",".webm",".mp3"}]
if media:
    selected=st.selectbox("Media",media,format_func=lambda p:p.name)
    if st.button("Transcribe"):
        try:
            from transcribe import transcribe
            st.success(str(transcribe(selected)))
        except Exception as e: st.error(str(e))
    if selected.suffix!=".mp3" and st.button("Extract screen text"):
        try:
            from visual import extract
            st.success(str(extract(selected)))
        except Exception as e: st.error(str(e))
sources=[f for f in root.iterdir() if f.name.endswith((".ocr.txt",".transcript.txt"))]
if sources:
    source=st.selectbox("Text source",sources,format_func=lambda p:p.name)
    permission=st.checkbox("Allow sending selected text to paid AI API")
    if st.button("Generate insight",disabled=not permission):
        try:
            from insight import analyze
            st.success(str(analyze(source)))
        except Exception as e: st.error(str(e))
from knowledge import index,search
q=st.text_input("Search knowledge")
if q:
    index(root)
    for name,body in search(q,root):
        st.text(name)
        st.text(body[:4000])
insights=[f for f in root.iterdir() if f.name.endswith(".insight.json")]
if insights:
    from export import markdown
    item=st.selectbox("Export insight",insights,format_func=lambda p:p.name)
    st.download_button("Export Markdown",markdown(item),file_name=item.name+".md")
