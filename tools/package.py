import os, zipfile, hashlib, struct, json, shutil

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT_DIR, 'build')
ROOT = os.path.join(BUILD, 'rx1jar')
TMP = os.path.join(BUILD, 'rx1-redesign.jar')
FINAL = os.path.join(ROOT_DIR, 'Rx1-Client-v7.57-MC26.3.jar')
os.makedirs(BUILD, exist_ok=True)

DEFAULT_DATE_TIME = (2026, 11, 27, 22, 19, 12)
ENTRY_DATE_TIMES = {
    'fabric.mod.json': (2026, 11, 27, 22, 19, 28),
    'net/rx1client/clickgui/ClickGuiIcons.class': (2026, 11, 27, 22, 33, 26),
    'net/rx1client/clickgui/components/FeatureButton.class': (2026, 11, 27, 22, 33, 26),
    'net/rx1client/hacks/ClickGuiHack.class': (2026, 11, 27, 22, 33, 26),
    'assets/rx1/dancingtaco1.png': (2026, 11, 27, 22, 34, 2),
    'assets/rx1/dancingtaco2.png': (2026, 11, 27, 22, 34, 2),
    'assets/rx1/dancingtaco3.png': (2026, 11, 27, 22, 34, 2),
    'assets/rx1/dancingtaco4.png': (2026, 11, 27, 22, 34, 2),
    'assets/rx1/icon.png': (2026, 11, 27, 22, 34, 2),
    'assets/rx1/rx1_128.png': (2026, 11, 27, 22, 34, 2),
    'net/rx1client/clickgui/components/RadarComponent.class': (2026, 11, 27, 22, 34, 46),
}

files = []
for dp, dn, fn in os.walk(ROOT):
    for name in fn:
        full = os.path.join(dp, name)
        rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
        files.append((rel, full))
files.sort()

with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for rel, full in files:
        zi = zipfile.ZipInfo.from_file(full, rel)
        zi.date_time = ENTRY_DATE_TIMES.get(rel, DEFAULT_DATE_TIME)
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi._compresslevel = 9
        with open(full, 'rb') as src:
            z.writestr(zi, src.read())

def cpvals(data):
    p = 8; n = struct.unpack('>H', data[p:p+2])[0]; p += 2; i = 1
    ints=[]; dbl=[]; utf=[]
    while i < n:
        tag=data[p]; p+=1
        if tag==1:
            ln=struct.unpack('>H',data[p:p+2])[0]; p+=2
            utf.append(bytes(data[p:p+ln])); p+=ln
        elif tag==3: ints.append(struct.unpack('>I',data[p:p+4])[0]); p+=4
        elif tag==4: p+=4
        elif tag==5: p+=8; i+=1
        elif tag==6: dbl.append(struct.unpack('>d',data[p:p+8])[0]); p+=8; i+=1
        elif tag in (7,8,16,19,20): p+=2
        elif tag in (9,10,11,12,17,18): p+=4
        elif tag==15: p+=3
        else: raise ValueError(f'bad tag {tag}')
        i+=1
    return ints, dbl, utf

with zipfile.ZipFile(TMP) as z:
    assert z.testzip() is None
    names = z.namelist()
    print('entries', len(names), 'classes', sum(1 for x in names if x.endswith('.class')))
    assert not any('wurst' in x.lower() and x != 'LICENSE-Wurst-Client.txt' for x in names), 'old path entries'
    for name in names:
        if name.endswith('.json'):
            json.loads(z.read(name))
    metadata_raw = z.read('fabric.mod.json')
    metadata = json.loads(metadata_raw)
    assert metadata['id'] == 'rx1', metadata
    assert metadata['name'] == 'Rx1 Client', metadata
    assert metadata['description'] == 'Rx1 Client', metadata
    assert metadata['authors'] == ['rx1'], metadata
    assert metadata['contact'] == {}, metadata
    assert metadata_raw == json.dumps(metadata, indent=2).encode('utf-8'), 'fabric.mod.json formatting'
    custom = metadata.get('custom')
    if isinstance(custom, dict):
        modmenu = custom.get('modmenu')
        assert not isinstance(modmenu, dict) or 'links' not in modmenu, metadata
        cache_hooks = custom.get('badoptimizations:cache_hooks')
        if isinstance(cache_hooks, dict):
            assert cache_hooks.get('lightmap') == 'net.rx1client.hacks.fullbright.BadOptimizationsLightmapHook', metadata
    for name in names:
        if not name.endswith('.class'): continue
        i,d,u = cpvals(z.read(name))
    gi,gd,gu = cpvals(z.read('net/rx1client/hacks/ClickGuiHack.class'))
    assert [hex(x) for x in gi] == ['0xeef2f5','0xe7490','0xb1220'], [hex(x) for x in gi]
    assert 0.78 in gd and 0.9 in gd, gd
    ci,cd,cu = cpvals(z.read('net/rx1client/clickgui/ClickGuiIcons.class'))
    assert 0xFF0E7490 in ci and 0xFF155E75 in ci
    ri,rd,ru = cpvals(z.read('net/rx1client/clickgui/components/RadarComponent.class'))
    assert 0xFF0E7490 in ri and 0xFF00FF00 not in ri
    fb = z.read('net/rx1client/clickgui/components/FeatureButton.class')
    pat = bytes([0xBC,0x06,0x59,0x03,0x0B,0x51,0x59,0x04,0x0C,0x51,0x59,0x05,0x0C,0x51])
    assert fb.count(pat)==1, 'cyan enabled color patch missing'
    bad=[]
    for name in names:
        if name.endswith('.class') and b'wurst' in z.read(name).lower():
            bad.append(name)
    assert not bad, bad
    print('validation OK; json/class/palette/branding checks passed')

sha = hashlib.sha256(open(TMP,'rb').read()).hexdigest()
print('tmp sha256', sha, 'bytes', os.path.getsize(TMP))
shutil.copyfile(TMP, FINAL)
print('final', FINAL, hashlib.sha256(open(FINAL,'rb').read()).hexdigest())
