"""Run the current trusted practical in a Linux Codespace, never in Pages."""
from pathlib import Path
import hashlib,json,os,re,subprocess as sp,sys,tempfile
root=Path(__file__).resolve().parent
p=Path(sys.argv[1]).resolve()
rel=p.relative_to(root)
if len(rel.parts)<3 or not re.fullmatch('semester-[1-8]',rel.parts[0]) or any(t.startswith('.') for t in rel.parts):
    sys.exit('Save under semester-2/cpp/Practical name/main.cpp or a similar subject path.')
source=p.read_bytes()
if not source.strip() or len(source)>65536: sys.exit('Save a nonempty source file up to 64 KiB.')
def run(cmd):
    sp.run(cmd,cwd=p.parent,check=True,timeout=60)
with tempfile.TemporaryDirectory() as tmp:
    binary=tmp+'/program'
    ext=p.suffix.lower()
    if ext in ('.cpp','.c'):
        run(['g++' if ext=='.cpp' else 'gcc',str(p),'-o',binary])
        cmd=['stdbuf','-o0',binary]
    elif ext=='.java':
        run(['javac','-d',tmp,str(p)])
        cmd=['java','-cp',tmp,p.stem]
    elif ext=='.py': cmd=[sys.executable,'-u',str(p)]
    elif ext=='.js': cmd=['node',str(p)]
    else: sys.exit('Use .cpp, .c, .py, .java or .js for Run practical.')
    data=bytearray()
    with sp.Popen(cmd,cwd=p.parent,stdout=sp.PIPE) as proc:
        try:
            while chunk:=proc.stdout.read1(4096):
                sys.stdout.buffer.write(chunk)
                sys.stdout.flush()
                data.extend(chunk)
                if len(data)>65536: sys.exit('Output exceeds 64 KiB. Nothing published.')
            if proc.wait()!=0: sys.exit('Run failed. Nothing published.')
        finally:
            if proc.poll() is None: proc.kill()
if p.read_bytes()!=source: sys.exit('Source changed. Save and run again.')
result=p.with_name(p.name+'.vybe.json')
if result.is_symlink(): sys.exit('Invalid output path.')
output=data.decode('utf-8','replace').replace('\r\n','\n').rstrip('\n')
result.write_text(json.dumps(dict(sha=hashlib.sha256(source.replace(b'\r\n',b'\n')).hexdigest(),output=output),ensure_ascii=False),encoding='utf-8')
print('\nCaptured output for',rel)
if not sys.stdin.isatty(): sys.exit()
def git(*args):
    return sp.check_output(['git',*args],cwd=root,text=True).strip()
if git('branch','--show-current')!='main' or not re.search(r'github\.com[:/]satyam-raaj/vybe-labs(?:\.git)?/?$',git('remote','get-url','--push','origin'),re.I):
    sys.exit('Saved locally. Publish from main in satyam-raaj/vybe-labs.')
if git('status','--porcelain','--untracked-files=no','--',str(rel)).startswith(('A ','M ')):
    print('The current saved version will be used.')
if input('Publish this source and its printed output publicly on GitHub? [y/N] ').strip().lower()!='y':sys.exit()
if p.read_bytes()!=source:sys.exit('Source changed. Run again.')
git('fetch','origin','main')
if git('rev-parse','HEAD')!=git('rev-parse','FETCH_HEAD'):sys.exit('Sync main in VS Code first, then run again.')
paths=[str(rel),str(result.relative_to(root))]
git('add','--',*paths)
if git('diff','--cached','--name-only','--',*paths):
    git('commit','--only','-m','Update lab '+p.name,'--',*paths)
    git('push','origin','HEAD:main')
    print('Pushed. Check Publish Vybe Labs in Actions.')
else:print('Already up to date.')
