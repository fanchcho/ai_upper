# 中文维护说明：实现 os-launch 对应的产品渲染或验证职责；边界见下方模块说明。
from pathlib import Path
s=Path('scripts/parity/final_port/identical_os.py').read_text()
s=s.replace("root=Path('.tmp/secret-service').resolve();runtime=root/'runtime';runtime.mkdir(exist_ok=True)","root=Path('.tmp/secret-service').resolve();runtime=Path('.tmp/recheck-a2d6365/os-runtime').resolve();runtime.mkdir(exist_ok=True)")
s=s.replace("config=root/'bus.conf'","config=runtime/'bus.conf'")
s=s.replace("'/tmp/ai-upper-reference-os-review'","'/tmp/ai-upper-recheck-a2d6365/.tmp/reference-os'").replace("'/tmp/ai-upper-os-review-'","'/tmp/ai-upper-recheck-a2d6365/.tmp/qml-os-'").replace("'/tmp/ai-upper-identical-reference-'","'/tmp/ai-upper-recheck-a2d6365/.tmp/electron-os-'")
s=s.replace("'.tmp/feature-review'","'.tmp/recheck-a2d6365'").replace("'.tmp/feature-review/electron-profile'","'.tmp/recheck-a2d6365/os-profile-b2e253a'")
s=s.replace('scripts/parity/final_port/qt_os.py','.tmp/recheck-a2d6365/qt_os.py').replace('scripts/parity/final_port/saved_ui.mjs','.tmp/recheck-a2d6365/saved_ui.mjs').replace('scripts/parity/extensions_reference_cdp.mjs','.tmp/recheck-a2d6365/os-cdp.mjs').replace('9344','9348')
s=s.replace("'.tmp/wm/usr/bin/xvfb-run','-a',",'').replace("env['XDG_CURRENT_DESKTOP']='GNOME'","env['XDG_CURRENT_DESKTOP']='GNOME';env['DISPLAY']=':186';env['FONTCONFIG_FILE']=str(Path('.tmp/recheck-a2d6365/fonts.conf').resolve())")
s=s.replace('out/final-port','docs/audit/recheck-a2d6365/os')
o=Path('docs/audit/recheck-a2d6365/os');o.mkdir(exist_ok=True)
q=Path('scripts/parity/final_port/qt_os.py').read_text().replace('out/final-port',str(o)).replace('.tmp/extensions-calibration/server.py','.tmp/recheck-a2d6365/server.py');q+='\nimport os;sys.stdout.flush();os._exit(0)\n';Path('.tmp/recheck-a2d6365/qt_os.py').write_text(q)
for src,dest in [('scripts/parity/final_port/saved_ui.mjs','saved_ui.mjs'),('scripts/parity/extensions_reference_cdp.mjs','os-cdp.mjs')]:Path('.tmp/recheck-a2d6365/'+dest).write_text(Path(src).read_text().replace('9344','9348').replace('out/final-port',str(o)))
exec(compile(s,'os-launch','exec'))
