import json,os,base64,urllib.request,re
from pathlib import Path
from urllib.parse import quote
def markdown(path):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    return "# ReelForge insight\n\n"+"\n\n".join("## "+k+"\n\n"+(v if isinstance(v,str) else json.dumps(v,indent=2)) for k,v in data.items())
def publish(path,repo,branch,target):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",repo): raise ValueError("Invalid repository")
    payload={"message":"Add reviewed insight","content":base64.b64encode(markdown(path).encode()).decode(),"branch":branch}
    req=urllib.request.Request("https://api.github.com/repos/"+repo+"/contents/"+quote(target,safe="/"),data=json.dumps(payload).encode(),headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],"Content-Type":"application/json"},method="PUT")
    with urllib.request.urlopen(req,timeout=30) as response: return json.load(response)
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("source");p.add_argument("--repo");p.add_argument("--branch");p.add_argument("--target");p.add_argument("--confirm",action="store_true")
    a=p.parse_args()
    if a.repo:
        if not (a.confirm and a.branch and a.target): p.error("Review first; supply branch, target and --confirm")
        print(publish(a.source,a.repo,a.branch,a.target)["content"]["html_url"])
    else: print(markdown(a.source))
