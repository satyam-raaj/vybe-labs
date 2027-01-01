"""Run the current trusted practical in a Linux Codespace, never in Pages."""
from pathlib import Path
import hashlib,json,os,re,subprocess as sp,sys,tempfile
root=Path(__file__).resolve().parent
requested=Path(sys.argv[1])
if requested.is_symlink() or not requested.is_file():sys.exit('Open a saved source file first.')
p=requested.resolve()
if not p.is_relative_to(root): sys.exit('Open a file inside vybe-labs.')
rel=p.relative_to(root)
if len(rel.parts)<3 or not re.fullmatch('semester-[1-8]',rel.parts[0]) or any(t.startswith('.') for t in rel.parts):
    sys.exit('Save under semester-2/cpp/Practical name/main.cpp or a similar subject path.')
if len(p.name)>120 or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 _+-]{0,70}',rel.parts[1]):
    sys.exit('Use a shorter filename and a subject folder like python or cpp.')
if p.stat().st_size>65536: sys.exit('Save a file up to 64 KiB.')
source=p.read_bytes()
try: source.decode('utf-8-sig')
except UnicodeError: sys.exit('Save the program as UTF-8 first.')
if not source.strip() or len(source)>65536: sys.exit('Save a nonempty source file up to 64 KiB.')
def run(cmd):
    try: sp.run(cmd,cwd=p.parent,check=True,timeout=60)
    except sp.CalledProcessError:sys.exit('Compilation failed. Nothing published.')
    except sp.TimeoutExpired:sys.exit('Compilation timed out. Nothing published.')
    except FileNotFoundError:sys.exit('Compiler unavailable. Nothing published.')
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
    if sys.argv[2:]==['--publish','--transcript'] and sys.stdin.isatty():
        import pty
        print('PUBLIC LAB • Source, visible inputs and terminal output will be shared. Use sample data only. Ctrl+C cancels.',flush=True)
        def capture(fd):
            block=os.read(fd,4096)
            data.extend(block)
            if len(data)>65536: sys.exit('Transcript too long. Nothing published.')
            return block
        os.chdir(p.parent)
        try:
            status=pty.spawn(cmd,master_read=capture)
        finally:
            os.chdir(root)
        if status!=0: sys.exit('Run cancelled or failed. Nothing published.')
    else:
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
if sys.argv[2:]==['--local']:sys.exit(0)
if p.read_bytes()!=source: sys.exit('Source changed. Save and run again.')
result=p.with_name(p.name+'.vybe.json')
if result.is_symlink(): sys.exit('Invalid output path.')
output=data.decode('utf-8','replace').replace('\r\n','\n').rstrip('\n')
output=re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]', '', output)
output=re.sub(r'[\x00-\x08\x0b-\x1f\x7f]', '', output)
snapshot=json.dumps(dict(sha=hashlib.sha256(source.replace(b'\r\n',b'\n')).hexdigest(),output=output),ensure_ascii=False).encode()
with tempfile.TemporaryDirectory(dir=p.parent) as staging:
    temp=Path(staging)/'capture'
    temp.write_bytes(snapshot)
    os.replace(temp,result)
print('\nOutput saved.')
publish=sys.argv[2:] in (['--publish'],['--publish','--transcript'])
if not publish and not sys.stdin.isatty(): sys.exit()
os.environ['GIT_LITERAL_PATHSPECS']='1'
def git(*args):
    try:return sp.check_output(['git',*args],cwd=root,text=True,timeout=45).strip()
    except (sp.CalledProcessError,sp.TimeoutExpired):
        sys.exit('Could not confirm publication. Check Git status and your connection before retrying.')
if git('branch','--show-current')!='main' or not re.fullmatch(r'(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)satyam-raaj/vybe-labs(?:\.git)?/?$',git('remote','get-url','--push','--all','origin'),re.I):
    sys.exit('Saved locally. Publish from main in satyam-raaj/vybe-labs.')
if git('status','--porcelain','--untracked-files=no','--',str(rel)).startswith(('A ','M ')):
    print('The current saved version will be used.')
if not publish and input('Publish this source and its printed output publicly on GitHub? [y/N] ').strip().lower()!='y':sys.exit()
if p.read_bytes()!=source:sys.exit('Source changed. Run again.')
git('fetch','--quiet','origin','main')
base=git('rev-parse','FETCH_HEAD')
if git('rev-parse','HEAD')!=base:sys.exit('Sync main in VS Code first, then run again.')
if p.read_bytes()!=source or result.read_bytes()!=snapshot:sys.exit('Files changed. Run again.')
paths=[str(rel),str(result.relative_to(root))]
if any(root.joinpath(name).is_symlink() for name in paths):sys.exit('Cannot publish linked files.')
git('add','--',*paths)
if git('diff','--cached','--name-only','--',*paths):
    git('commit','--quiet','--only','-m','Update lab '+p.name,'--',*paths)
    commit=git('rev-parse','HEAD')
    if git('rev-parse',commit+'^')!=base:sys.exit('Branch changed. Review the local commit before pushing.')
    for name,expected in zip(paths,[source,snapshot]):
        if sp.check_output(['git','show',commit+':'+name],cwd=root)!=expected:
            sys.exit('Committed files differ from the run. Review locally before publishing.')
    git('push','--quiet','origin',commit+':main')
    print('Pushed. Check Publish Vybe Labs in Actions.')
else:print('Already up to date.')
