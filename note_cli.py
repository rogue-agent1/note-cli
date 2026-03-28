#!/usr/bin/env python3
"""note_cli - Quick note-taking from the command line."""
import sys, os, datetime, glob
NOTES_DIR=os.path.expanduser("~/.notes")
def ensure_dir(): os.makedirs(NOTES_DIR, exist_ok=True)
def add(text, tag=None):
    ensure_dir(); now=datetime.datetime.now()
    fname=now.strftime("%Y%m%d_%H%M%S")+".md"
    path=os.path.join(NOTES_DIR, fname)
    with open(path,"w") as f:
        if tag: f.write(f"tags: {tag}\n\n")
        f.write(text+"\n")
    print(f"Saved: {fname}")
def ls(n=10):
    ensure_dir(); files=sorted(glob.glob(os.path.join(NOTES_DIR,"*.md")),reverse=True)[:n]
    for f in files:
        name=os.path.basename(f)
        with open(f) as fh: preview=fh.readline().strip()[:60]
        print(f"  {name}: {preview}")
    if not files: print("  No notes yet!")
def search(query):
    ensure_dir()
    for f in sorted(glob.glob(os.path.join(NOTES_DIR,"*.md"))):
        with open(f) as fh: content=fh.read()
        if query.lower() in content.lower():
            print(f"  {os.path.basename(f)}:")
            for i,line in enumerate(content.split("\n")):
                if query.lower() in line.lower(): print(f"    L{i+1}: {line.strip()[:70]}")
def show(fname):
    path=os.path.join(NOTES_DIR, fname)
    if os.path.exists(path):
        with open(path) as f: print(f.read())
    else: print(f"Not found: {fname}")
if __name__=="__main__":
    if len(sys.argv)<2: ls(); sys.exit(0)
    cmd=sys.argv[1]
    if cmd=="add": add(" ".join(sys.argv[2:]))
    elif cmd=="search": search(sys.argv[2])
    elif cmd=="show": show(sys.argv[2])
    elif cmd=="list": ls(int(sys.argv[2]) if len(sys.argv)>2 else 10)
    else: add(" ".join(sys.argv[1:]))
