from pathlib import Path
import subprocess,tempfile
def extract(path):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg","-nostdin","-i",str(path),"-vf","fps=1/5","-frames:v","120",str(Path(tmp)/"%04d.png")],check=True,capture_output=True,timeout=300)
        lines=[]
        for i,f in enumerate(sorted(Path(tmp).glob("*.png"))):
            p=subprocess.run(["tesseract",str(f),"stdout"],capture_output=True,text=True,check=True,timeout=30)
            lines.append(f"[~{i*5}s] {p.stdout}")
    out=Path(str(path)+".ocr.txt")
    out.write_text("\n".join(lines),encoding="utf-8")
    return out
if __name__=="__main__":
    import sys
    print(extract(sys.argv[1]))
