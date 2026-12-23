import json, os, tempfile
from pathlib import Path
class Library:
    def __init__(self,path,starter):
        self.path=Path(path); self.rows=json.loads(self.path.read_text(encoding='utf-8')) if self.path.exists() else [starter]
    def save(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        fd,p=tempfile.mkstemp(dir=self.path.parent)
        try:
            with os.fdopen(fd,'w',encoding='utf-8') as f: json.dump(self.rows,f,ensure_ascii=False,indent=2)
            os.replace(p,self.path)
        finally:
            if os.path.exists(p): os.unlink(p)
    def put(self,row,index=None):
        if not row[0].strip(): raise ValueError('Title or question is required')
        if index is None: self.rows.append(row)
        else: self.rows[index]=row
        self.save()
    def export(self,path):
        Path(path).write_text('\n\n'.join('\n'.join(r) for r in self.rows),encoding='utf-8')
