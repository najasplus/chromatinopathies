"""Read only selected observation metadata through a bounded range cache."""
import csv, datetime, hashlib, io, json, os, re, resource, sys, time, urllib.request
from pathlib import Path
import h5py
from acquire import Direct

block=131072
log=Path('ranges.tsv')
root=Path('../../cache')
def charges(file):
    with open(file) as f:
        return sum(int(row['charged']) for row in csv.DictReader(f,delimiter='\t'))

class Remote(io.RawIOBase):
    def __init__(self,age,online):
        assert age in ('E14','P4','P14')
        self.url=f'https://adameykolab.hifo.meduniwien.ac.at/cellxgene/download/.2026_Nature_Schwarz/Cerebral_cortex_{age}.h5ad'
        self.folder=root/('obs_'+age)
        self.folder.mkdir(exist_ok=True)
        self.age,self.online,self.pos,self.size=age,online,0,None
        self.get(0)

    def get(self,i):
        path=self.folder/str(i)
        if path.exists():
            data=path.read_bytes()
            with open(log) as f:
                rec=next(r for r in csv.DictReader(f,delimiter='\t') if r['age']==self.age and int(r['block'])==i and r['sha256']==hashlib.sha256(data).hexdigest())
            size=int(rec['size'])
        else:
            if not self.online:
                raise RuntimeError(f'missing block {i}')
            if not log.exists():
                log.write_text('utc\tage\tblock\tsize\tcharged\tsha256\tseconds\tstatus\n')
            if charges('../snapshot.tsv')+charges('attempts.tsv')+charges(log)+block>150000000:
                raise RuntimeError('metadata cap')
            start=i*block
            end=start+block-1
            request=urllib.request.Request(self.url,headers={'Range':f'bytes={start}-{end}','Accept-Encoding':'identity'})
            t=time.monotonic()
            utc=datetime.datetime.now(datetime.UTC).isoformat()
            size,sha,status=0,'','failed'
            try:
                with urllib.request.build_opener(Direct).open(request,timeout=25) as r:
                    cr=r.headers.get('Content-Range','')
                    match=re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)',cr)
                    if r.status!=206 or not match:
                        raise ValueError((r.status,cr))
                    lo,hi,size=map(int,match.groups())
                    if lo!=start or hi!=min(end,size-1):
                        raise ValueError(cr)
                    data=r.read(block)
                    if len(data)!=hi-lo+1:
                        raise ValueError('truncated')
                    sha=hashlib.sha256(data).hexdigest()
                    status='206'
            finally:
                with open(log,'a') as f:
                    print(utc,self.age,i,size,block,sha,round(time.monotonic()-t,3),status,sep='\t',file=f)
            path.write_bytes(data)
        if self.size and self.size!=size:
            raise ValueError('size changed')
        self.size=size
        return data

    def seek(self,offset,whence=0):
        self.pos=(0,self.pos,self.size)[whence]+offset
        return self.pos

    def tell(self):
        return self.pos

    def readinto(self,buf):
        n=0
        while n<len(buf) and self.pos<self.size:
            i,j=divmod(self.pos,block)
            data=self.get(i)[j:j+len(buf)-n]
            buf[n:n+len(data)]=data
            self.pos+=len(data)
            n+=len(data)
        return n

if __name__=='__main__':
    age=sys.argv[1]
    with h5py.File(Remote(age,'--online' in sys.argv),'r') as f:
        obs=f['obs']
        print(age,list(obs),flush=True)
        def decode(name):
            node=obs[name]
            if isinstance(node,h5py.Group):
                cats=node['categories'].asstr()[:]
                codes=node['codes'][:]
                if min(codes)<0 or max(codes)>=len(cats):
                    raise ValueError(name)
                return cats[codes].tolist()
            return node.asstr()[:].tolist()
        fields=['sample','sample_name','genotype','sex','timepoint','tissue','Used_Hash','orig.ident','final_annotation_merged']
        values={}
        for name in fields:
            if name in obs:
                values[name]=decode(name)
                print(name,len(values[name]),len(set(values[name])),values[name][:1],flush=True)
        (root/('obs_'+age)/'columns.json').write_text(json.dumps(values))
