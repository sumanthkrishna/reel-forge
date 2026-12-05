from pathlib import Path
def transcribe(path):
    from faster_whisper import WhisperModel
    model=WhisperModel("base",device="cpu",compute_type="int8")
    segments,_=model.transcribe(str(path))
    output=Path(str(path)+".transcript.txt")
    output.write_text("\n".join(f"[{s.start:.1f}s] {s.text}" for s in segments),encoding="utf-8")
    return output
if __name__=="__main__":
    import sys
    print(transcribe(sys.argv[1]))
