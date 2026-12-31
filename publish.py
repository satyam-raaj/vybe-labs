"""Build a static catalogue. Never execute students' source code."""
import json, re
from pathlib import Path
out=Path('_site')
out.mkdir(exist_ok=True)
names={'cpp':'Programming Using C++','python':'Python','dms':'Discrete Mathematical Structures','pfc':'Probability for Computing'}
def read(p):
    if p.is_symlink() or not p.is_file() or p.stat().st_size>65536:
        raise ValueError(f'Expected a regular UTF-8 file up to 64 KiB: {p}')
    return p.read_text(encoding='utf-8-sig').rstrip()
for sem in range(1,9):
    root=Path(f'semester-{sem}')
    if root.is_symlink(): raise ValueError(root)
    rows=[]
    for p in sorted(root.glob('*/*')):
        if p.suffix.lower() not in {'.cpp','.c','.py','.java','.js','.sql','.r','.cs','.html'}: continue
        if p.parent.is_symlink() or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 _+-]{0,70}',p.parent.name): raise ValueError(p)
        stem=p.stem.replace('-',' ').replace('_',' ')
        subject=names.get(p.parent.name,p.parent.name.replace('-',' ').title())
        row=dict(subject=subject,title=stem.title(),file=p.name,code=read(p))
        for key in ['question','output']:
            extra=p.with_suffix('.'+key+'.txt')
            if extra.exists(): row[key]=read(extra)
        if not row['code'] or len(p.name)>120: raise ValueError(p)
        rows.append(row)
    data=json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode()
    if len(data)>1048576 or len(rows)>300: raise ValueError(f'Semester {sem} exceeds 1 MiB or 300 files')
    (out/f'sem-{sem}.json').write_bytes(data)
    print(sem,len(rows),len(data))
(out/'index.html').write_text('<title>Vybe Labs</title><h1>Vybe Labs</h1><a href="https://vybecampus.live/">Open Vybe Campus</a>')
