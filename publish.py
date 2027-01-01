"""Build a static catalogue. Never execute students' source code."""
import json, re, hashlib
from pathlib import Path
out=Path('_site')
out.mkdir(exist_ok=True)
names={'cpp':'Programming Using C++','python':'Python','dms':'Discrete Mathematical Structures','pfc':'Probability for Computing'}
def read(p):
    if p.is_symlink() or not p.is_file() or p.stat().st_size>65536:
        raise ValueError(f'Expected a regular UTF-8 file up to 64 KiB: {p}')
    return p.read_text(encoding='utf-8-sig').rstrip()
def split_output(path, source):
    """Read a final example transcript as data. Never evaluate the program."""
    ext = path.suffix.lower()
    if ext == '.py':
        import ast, tokenize, io
        try:
            body = ast.parse(source).body
            if len(body) < 2 or not isinstance(body[-1], ast.Expr):
                return None
            node = body[-1].value
            if not isinstance(node, ast.Constant) or not isinstance(node.value, str) or node.col_offset:
                return None
            before, tail = source.splitlines(keepends=True), node.lineno - 1
            text = ''.join(before[tail:])
            tokens = tokenize.generate_tokens(io.StringIO(text).readline)
            token = next(tokens)
            if token.type != tokenize.STRING or token.string != text:
                return None
            match = re.fullmatch(r"""[rR]?("{3}|'{3})(.*)\1""", text, re.S)
            if not match:
                return None
            code, output = ''.join(before[:tail]).rstrip(), match[2]
        except (SyntaxError, ValueError, RecursionError, tokenize.TokenError, StopIteration):
            return None
    elif ext in {'.cpp','.c','.java','.js','.cs','.sql'} and source.endswith('*/'):
        start = source.rfind('\n/*')
        if start < 0:
            return None
        code, output = source[:start].rstrip(), source[start+3:-2]
        if '*/' in output or not re.match(r'(?i)\s*output[ \t]*(?::|\n)', output):
            return None
    else:
        return None
    output = output.strip('\n')
    output = re.sub(r'(?i)^[ \t]*output[ \t]*:?[ \t]*\n', '', output, count=1)
    output = re.sub(r'(?i)^[ \t]*output[ \t]*:[ \t]?', '', output, count=1) if '\n' not in output else output
    return (code, output) if code and output.strip() else None

for sem in range(1,9):
    root=Path(f'semester-{sem}')
    if root.is_symlink(): raise ValueError(root)
    rows=[]
    for p in sorted(root.rglob('*')):
        if not p.is_file() or len(p.relative_to(root).parts)<2 or any(v.startswith('.') for v in p.relative_to(root).parts): continue
        if p.suffix.lower() not in {'.cpp','.c','.py','.java','.js','.sql','.r','.cs','.html'}: continue
        folder=p.relative_to(root).parts[0]
        if any(q.is_symlink() for q in p.parents)  or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 _+-]{0,70}',folder): raise ValueError(p)
        stem=p.stem.replace('-',' ').replace('_',' ')
        subject=names.get(folder,folder.replace('-',' ').title())
        if len(p.relative_to(root).parts)>2: stem=p.parent.name.replace('-',' ').replace('_',' ')
        parts=p.relative_to(root).parts
        group=' / '.join(parts[1:-1]).replace('_',' ') or subject
        row=dict(folder=group,subject=subject,title=stem.title(),file=p.name,code=read(p))
        for key in ['question','output']:
            extra=p.with_suffix('.'+key+'.txt')
            if extra.exists(): row[key]=read(extra)
        capture=p.with_name(p.name+'.vybe.json')
        if capture.exists():
            if capture.is_symlink() or capture.stat().st_size>400000: raise ValueError(capture)
            saved=json.loads(capture.read_text(encoding='utf-8'))
            row.pop('output',None)
            if saved['sha']==hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest():
                row['output']=saved['output']
        example = split_output(p, row['code'])
        if example:
            row['code'], row['output'] = example
        if not row['code'] or len(p.name)>120: raise ValueError(p)
        rows.append(row)
    rows.sort(key=lambda x:(x['folder'].casefold(),x['file'].casefold()))
    revision=hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()[:24] if rows else ''
    if rows: rows[0]['revision']=revision
    (out/f'rev-{sem}.json').write_text(json.dumps(revision))
    data=json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode()
    if len(data)>1048576 or len(rows)>300: raise ValueError(f'Semester {sem} exceeds 1 MiB or 300 files')
    (out/f'sem-{sem}.json').write_bytes(data)
    print(sem,len(rows),len(data))
(out/'index.html').write_text('<title>Vybe Labs</title><h1>Vybe Labs</h1><a href="https://vybecampus.live/">Open Vybe Campus</a>')
