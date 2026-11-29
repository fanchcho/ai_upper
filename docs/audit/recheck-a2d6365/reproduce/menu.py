# 中文维护说明：实现 menu 对应的产品渲染或验证职责；边界见下方模块说明。
import os,subprocess,pathlib
R=pathlib.Path.cwd();O=R/'docs/audit/recheck-a2d6365/menu-a2d6365';O.mkdir(exist_ok=True)
s=pathlib.Path('scripts/parity/extensions_roles_evidence.py').read_text().replace("Path('out/extensions-roles')",repr(O)).replace('.tmp/extensions-calibration/server.py','.tmp/recheck-a2d6365/server.py')
s=s.replace(repr(O),'Path('+repr(str(O))+')');s=s.replace("trigger.forceActiveFocus();QTest.keyClick(w,Qt.Key_Down)","trigger.forceActiveFocus();QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(600,343))");s=s.replace("def key(k,expected=None):","print('INITIAL_MENU', popup.property('height'), popup.property('contentItem').property('contentY'), popup.property('contentItem').property('height'),flush=True);shot('menu-initial')\ndef key(k,expected=None):");s+='\nimport os;sys.stdout.flush();os._exit(0)\n'
p=R/'.tmp/recheck-a2d6365/avatar-shot.py';p.write_text(s)
e=os.environ.copy();e.update(QT_QPA_PLATFORM='offscreen',QT_QUICK_BACKEND='software',LD_LIBRARY_PATH=str(R/'.tmp/wm/usr/lib/aarch64-linux-gnu'),XDG_DATA_HOME=str(R/'.tmp/recheck-a2d6365/avatar-data'),TMPDIR=str(R/'.tmp/recheck-a2d6365'),FONTCONFIG_FILE=str(R/'.tmp/recheck-a2d6365/fonts.conf'))
for theme in ['dark','light']:
 e['AI_UPPER_HOME']='/tmp/ai-upper-recheck-a2d6365/.tmp/menu-a2d6365-'+theme
 with (O/(theme+'.log')).open('w') as f:r=subprocess.run([str(R/'.venv/bin/python'),str(p),theme],env=e,stdout=f,stderr=subprocess.STDOUT)
 print(theme,r.returncode,flush=True)
