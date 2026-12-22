import os
for f in ['_fix.py','_audit.py','_audit.txt','_scratch.html']:
  if os.path.exists(f): os.remove(f); print('removed',f)
