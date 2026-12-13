from source import Census, limits
limits()
import h5py
s=Census()
with h5py.File(s,'r') as f:
    print(list(f),list(f['obs']),list(f['raw/var']),dict(f['raw/X'].attrs))
    for k in ['disease','suspension_type','assay','development_stage','tissue','cell_type','donor_id','is_primary_data']:
        v=f['obs'][k]
        print(k, (v['categories'].shape if k=='donor_id' else v['categories'].asstr()[:20]) if hasattr(v,'keys') else v.shape)
    for k in f['raw/X']:
        print(k,f['raw/X'][k].chunks)
print(s.reserved)
