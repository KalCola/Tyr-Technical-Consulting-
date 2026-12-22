import os
pats=['541512','541611','across the United States across','Zero raw intake','encrypted channel','lands in inboxes','localStorage','SAQ','37 services','clean-loop','intake_start','canonical','24-hour','Full legal']
for root,dirs,files in os.walk('.'):
  dirs[:]=[d for d in dirs if d not in ('.git','android','app')]
  for f in files:
    p=os.path.join(root,f)
    if f in ('_fix.py','_audit.py'): continue
    try: lines=open(p,errors='ignore').read().splitlines()
    except: continue
    for i,l in enumerate(lines,1):
      for pat in pats:
        if pat.lower() in l.lower(): print(pat,p,i,l.strip()[:220])
#a
