import subprocess, resource, time, datetime
start=time.monotonic()
print(datetime.datetime.now(datetime.UTC).isoformat(),flush=True)
r=subprocess.run(['bash','replay.sh'])
print('seconds',round(time.monotonic()-start,3),'peak_child_KiB',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
raise SystemExit(r.returncode)
