import os,subprocess
for s in [1,1.25,1.5]:
 for v in ["default","disabled","enabled"]:
  r=subprocess.run(["python",".tmp/physical-2c3eb4b/lcd.py"],env=os.environ|{"AUDIT_DPI":str(s),"LCD_VARIANT":v})
  print(s,v,r.returncode,flush=True)
  if r.returncode:raise SystemExit(r.returncode)
