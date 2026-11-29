# 中文维护说明：实现 lcd-all 对应的产品渲染或验证职责；边界见下方模块说明。
import os,subprocess
for s in [1,1.25,1.5]:
 for v in ["default","disabled","enabled"]:
  r=subprocess.run(["python",".tmp/physical-2c3eb4b/lcd.py"],env=os.environ|{"AUDIT_DPI":str(s),"LCD_VARIANT":v})
  print(s,v,r.returncode,flush=True)
  if r.returncode:raise SystemExit(r.returncode)
