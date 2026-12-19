"""Generate the downstream font manifest. Run python release.py build after build.py."""
import sys,hashlib,json,re
from pathlib import Path
from fontTools.ttLib import TTFont
def create(directory):
    folder=Path(directory).resolve()
    name='WAAKUFold-SemiBold'
    desktop,web=[folder/(name+suffix) for suffix in ('.ttf','.woff2')]
    license_file=folder/'OFL.txt'
    if not license_file.exists():license_file=folder.parent/'OFL.txt'
    t=TTFont(desktop,lazy=True);w=TTFont(web,lazy=True)
    version=t['name'].getDebugName(5).removeprefix('Version ')
    assert re.fullmatch(r'\d+\.\d{3}',version)
    for f in [t,w]:
        assert f['name'].getDebugName(16)=='WAAKU Fold' and f['OS/2'].usWeightClass==600
        assert f['name'].getDebugName(5)=='Version '+version
        assert f['name'].getDebugName(13).strip()==license_file.read_text('utf-8').strip()
    obj={'version':version,'family':'WAAKU Fold','weight':600,'postscript':name,'license':'OFL-1.1','files':{}}
    for fmt,p in [('ttf',desktop),('woff2',web),('license',license_file)]:
        obj['files'][fmt]={'name':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'url':f'https://raw.githubusercontent.com/baphont/WAAKU-Fold/v{version}/{p.name}'}
    return (json.dumps(obj,indent=2,ensure_ascii=False)+'\n').encode()
if __name__=='__main__':
    d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    (d/'release.json').write_bytes(create(d))
