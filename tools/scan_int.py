import os,struct,sys
def ints(path):
    d=open(path,'rb').read()
    if d[:4]!=b'\xca\xfe\xba\xbe': return []
    p=8
    n=struct.unpack('>H',d[p:p+2])[0]; p+=2
    out=[]
    i=1
    while i<n:
        tag=d[p]; p+=1
        if tag==1:
            ln=struct.unpack('>H',d[p:p+2])[0]; p+=2+ln
        elif tag in (3,4):
            v=struct.unpack('>i',d[p:p+4])[0]; p+=4
            if tag==3: out.append(v)
        elif tag in (5,6):
            p+=8; i+=1
        elif tag in (7,8,16,19,20):
            p+=2
        elif tag in (9,10,11,12,17,18):
            p+=4
        elif tag==15:
            p+=3
        else:
            raise Exception('tag %d in %s'%(tag,path))
        i+=1
    return out
scan_root = sys.argv[1] if len(sys.argv) > 1 else 'net'
for root,_,files in os.walk(scan_root):
    for f in files:
        if f.endswith('.class'):
            fp=os.path.join(root,f)
            for v in ints(fp):
                u=v & 0xffffffff
                if u>=0x80000000 and u<=0xffffffff:
                    print('%08X  %s'%(u,fp))
