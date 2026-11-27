import os, struct, shutil, json, sys, zipfile

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT_DIR, 'build')
SRC = os.path.join(BUILD, 'wjar')
DST = os.path.join(BUILD, 'rx1jar')
SRC_JAR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT_DIR, 'Wurst-Client-v7.57-MC26.3.jar')

REPL=[
 (b'wurstclient', b'rx1client'),
 (b'WurstClient', b'Rx1Client'),
 (b'WURSTCLIENT', b'RX1CLIENT'),
 (b'wurst', b'rx1'),
 (b'Wurst', b'Rx1'),
 (b'WURST', b'RX1'),
]

def rep_bytes(b):
    for a,c in REPL:
        b=b.replace(a,c)
    return b

def rep_str(s):
    for a,c in REPL:
        s=s.replace(a.decode(), c.decode())
    return s

# per-class integer constant patches: old int -> new int
INT_PATCH={
 'net/wurstclient/hacks/ClickGuiHack.class': {
    4210752: 0x2B2B33,   # Background 0x404040 -> dark blue-gray
    1052688: 0x7C3AED,   # Accent 0x101010 -> violet
 },
}

def rewrite_class(data, int_patch):
    assert data[:4]==b'\xca\xfe\xba\xbe'
    out=bytearray(data[:8])
    p=8
    cpcount=struct.unpack('>H',data[p:p+2])[0]
    out+=data[p:p+2]; p+=2
    i=1
    while i<cpcount:
        tag=data[p]; p+=1
        if tag==1:
            ln=struct.unpack('>H',data[p:p+2])[0]; p+=2
            s=data[p:p+ln]; p+=ln
            s=rep_bytes(s)
            out.append(1); out+=struct.pack('>H',len(s)); out+=s
        elif tag==3:
            v=struct.unpack('>i',data[p:p+4])[0]; p+=4
            nv=int_patch.get(v,v)
            out.append(3); out+=struct.pack('>i',nv)
        elif tag==4:
            out.append(4); out+=data[p:p+4]; p+=4
        elif tag in (5,6):
            out.append(tag); out+=data[p:p+8]; p+=8; i+=1
        elif tag in (7,8,16,19,20):
            out.append(tag); out+=data[p:p+2]; p+=2
        elif tag in (9,10,11,12,17,18):
            out.append(tag); out+=data[p:p+4]; p+=4
        elif tag==15:
            out.append(tag); out+=data[p:p+3]; p+=3
        else:
            raise RuntimeError('unknown cp tag %d' % tag)
        i+=1
    out+=data[p:]
    return bytes(out)

TEXT_EXT={'.json','.txt','.accesswidener','.fsh','.vsh','.mf','.properties','.cfg','.toml'}
skip_content=lambda name: name.startswith('LICENSE')

def patch_mod_metadata(data):
    obj=json.loads(data.decode('utf-8'))
    obj['description']='Rx1 Client'
    obj['authors']=['rx1']
    obj['contact']={}
    custom=obj.get('custom')
    if isinstance(custom,dict):
        modmenu=custom.get('modmenu')
        if isinstance(modmenu,dict):
            modmenu.pop('links',None)
            if not modmenu:
                custom.pop('modmenu',None)
    return json.dumps(obj,indent=2).encode('utf-8')

if not os.path.exists(os.path.join(SRC, 'fabric.mod.json')):
    os.makedirs(SRC, exist_ok=True)
    with zipfile.ZipFile(SRC_JAR) as z:
        for info in z.infolist():
            rel = info.filename.replace('\\', '/')
            if rel.startswith('/') or '..' in rel.split('/'):
                raise RuntimeError('unsafe jar entry: ' + info.filename)
            z.extract(info, SRC)

if os.path.exists(DST): shutil.rmtree(DST)
os.makedirs(DST)

nclass=0; ntext=0; ncopy=0
for root,dirs,files in os.walk(SRC):
    for f in files:
        src=os.path.join(root,f)
        rel=os.path.relpath(src,SRC)
        newrel=rel if skip_content(os.path.basename(rel)) else rep_str(rel)
        dst=os.path.join(DST,newrel)
        os.makedirs(os.path.dirname(dst),exist_ok=True)
        if f.endswith('.class'):
            data=open(src,'rb').read()
            patch=INT_PATCH.get(rel.replace(os.sep,'/'),{})
            open(dst,'wb').write(rewrite_class(data,patch))
            nclass+=1
        else:
            data=open(src,'rb').read()
            ext=os.path.splitext(f)[1].lower()
            if ext in TEXT_EXT and not skip_content(f):
                data=rep_bytes(data)
                if newrel=='fabric.mod.json':
                    data=patch_mod_metadata(data)
                ntext+=1
            else:
                ncopy+=1
            open(dst,'wb').write(data)
print('classes',nclass,'text',ntext,'copied',ncopy)
