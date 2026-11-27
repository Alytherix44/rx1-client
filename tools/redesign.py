import struct, os, sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(ROOT_DIR, 'build', 'rx1jar')

INT_PATCH = {
    'net/rx1client/hacks/ClickGuiHack.class': {
        0x2B2B33: 0xEEF2F5,
        0x7C3AED: 0x0E7490,
        0xF0F0F0: 0x0B1220,
    },
    'net/rx1client/clickgui/ClickGuiIcons.class': {
        0xFF00FF00: 0xFF0E7490,
        0xFF00D900: 0xFF155E75,
    },
    'net/rx1client/clickgui/components/RadarComponent.class': {
        0xFF00FF00: 0xFF0E7490,
    },
}

DOUBLE_PATCH = {
    'net/rx1client/hacks/ClickGuiHack.class': {
        0.5: 0.78,
        0.75: 0.9,
    },
}

def patch_cp(path, imap, dmap):
    data = bytearray(open(path, 'rb').read())
    p = 8
    n = struct.unpack('>H', data[p:p+2])[0]; p += 2
    i = 1
    changed = []
    while i < n:
        tag = data[p]; p += 1
        if tag == 1:
            ln = struct.unpack('>H', data[p:p+2])[0]; p += 2 + ln
        elif tag == 3:
            old = struct.unpack('>I', data[p:p+4])[0]
            if old in imap:
                new = imap[old]
                data[p:p+4] = struct.pack('>I', new & 0xFFFFFFFF)
                changed.append(('int', hex(old), hex(new)))
            p += 4
        elif tag == 4:
            p += 4
        elif tag == 5:
            p += 8; i += 1
        elif tag == 6:
            old = struct.unpack('>d', data[p:p+8])[0]
            if old in dmap:
                new = dmap[old]
                data[p:p+8] = struct.pack('>d', new)
                changed.append(('double', old, new))
            p += 8; i += 1
        elif tag in (7, 8, 16, 19, 20):
            p += 2
        elif tag in (9, 10, 11, 12, 17, 18):
            p += 4
        elif tag == 15:
            p += 3
        else:
            raise SystemExit(f'unknown tag {tag} in {path} at {p}')
        i += 1
    open(path, 'wb').write(data)
    return changed

def patch_featurebutton(path):
    data = bytearray(open(path, 'rb').read())
    pat = bytes([0xBC,0x06,0x59,0x03,0x0B,0x51,0x59,0x04,0x0C,0x51,0x59,0x05,0x0B,0x51])
    cnt = data.count(pat)
    if cnt != 1:
        raise SystemExit(f'FeatureButton green pattern count={cnt}')
    off = data.find(pat)
    data[off+12] = 0x0C
    open(path, 'wb').write(data)
    return off

for rel, imap in INT_PATCH.items():
    path = os.path.join(ROOT, rel)
    ch = patch_cp(path, imap, DOUBLE_PATCH.get(rel, {}))
    print(rel, 'patched', ch)

# classes with only double patches
for rel, dmap in DOUBLE_PATCH.items():
    if rel in INT_PATCH:
        continue
    path = os.path.join(ROOT, rel)
    ch = patch_cp(path, {}, dmap)
    print(rel, 'patched', ch)

off = patch_featurebutton(os.path.join(ROOT, 'net/rx1client/clickgui/components/FeatureButton.class'))
print('FeatureButton enabled color -> cyan at code offset', off)
