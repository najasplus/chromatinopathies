import resource, time, subprocess, datetime
from slices import charges
print(datetime.datetime.now(datetime.UTC).isoformat(),flush=True)
start=time.monotonic()
subprocess.run(['bash','replay.sh'],check=True)
print('elapsed_s',round(time.monotonic()-start,3),'peak_child_KiB',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
print('study_charged_bytes',sum(charges(p) for p in ['../snapshot.tsv','attempts.tsv','ranges.tsv']))
