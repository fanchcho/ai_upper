# 中文维护说明：模块职责 — wheel, shot, visual
import os,sys,json,time
from pathlib import Path
sys.path[:0]=['app/src','tests/app']
from PySide6.QtGui import QGuiApplication,QWheelEvent
from PySide6.QtCore import QPoint,QPointF,QObject,Qt,QFile,QCollator,QLocale
from PySide6.QtTest import QTest
from pytest import MonkeyPatch
from test_qml_settings_provider import _build_window,_pump
Path(os.environ['XDG_DATA_HOME']).mkdir(parents=True,exist_ok=True)
app=QGuiApplication([])
home=Path(os.environ['AI_UPPER_HOME']);home.mkdir(parents=True,exist_ok=True)
w,b,s,v,t,e=_build_window(home,MonkeyPatch(),'chat')
fixture=s.home
def wheel(x,y):
 point=QPointF(x,y)
 event=QWheelEvent(point,QPointF(w.mapToGlobal(point.toPoint())),QPoint(),QPoint(0,-10000),Qt.NoButton,Qt.NoModifier,Qt.ScrollUpdate,False)
 app.sendEvent(w,event);_pump(app,.4)
for name in ['alpha','beta']:
 p=fixture/'skills'/name;p.mkdir(parents=True);(p/'SKILL.md').write_text(f'---\nname: {name}\n---\n# {name}\n\n'+('Detailed instructions.\n\n'*70))
from mvvm.services.plugin_identity import shared_store
os.environ['DEVA_ASSETS_DIR']=str(Path('app/assets').resolve())
shared_store().ensure_seeded()
p=fixture/'deva'/'personas';p.mkdir(parents=True,exist_ok=True)
for name in ['reviewer','writer','tester','designer','analyst']:(p/(name+'.md')).write_text(f'---\nname: {name}\n---\nPersona\n')
server=Path('.tmp/extensions-calibration/server.py').resolve()
server.parent.mkdir(parents=True,exist_ok=True)
server.write_text("import json,sys\nTOOLS=[{'name':'echo','description':'Echo input'}, {'name':'read_file','description':'Read a file from the workspace and return the complete contents with line numbers for review.'}, {'name':'list_files','description':'List workspace files'}]\nfor line in sys.stdin:\n r=json.loads(line)\n if 'id' not in r: continue\n result={'protocolVersion':'2025-06-18','capabilities':{},'serverInfo':{'name':'layout-fixture','version':'1'}} if r['method']=='initialize' else {'tools':[dict(t,inputSchema={'type':'object'}) for t in TOOLS]} if r['method']=='tools/list' else {}\n print(json.dumps({'jsonrpc':'2.0','id':r['id'],'result':result}),flush=True)\n")
(fixture/'mcp.json').write_text(json.dumps({'mcpServers':{'echo':{'name':'Echo','transport':'stdio','command':sys.executable,'args':[str(server)]},'fail':{'name':'Failure','transport':'stdio','command':'/missing-test-command'},'idle':{'name':'Off','transport':'http','url':'http://127.0.0.1:9'}}}))
s.set_config({'theme':sys.argv[1],'locale':'en','skills':{'enabled':{'beta':False},'roles':{'alpha':['reviewer','writer','tester','designer','analyst']}},'mcp':{'enabled':{'echo':True,'fail':True,'idle':False}}});b._apply_theme();w.setProperty('page','settings-extensions');_pump(app,2)
out=Path('docs/audit/deep-boundary/pixel');theme=sys.argv[1]
def shot(name):
 assert w.grabWindow().save(str(out/(theme+'-'+name+'.png')))
 def walk(item):
  yield item
  for child in item.childItems():yield from walk(child)
 data=[]
 for o in walk(w.contentItem()):
  if o.property('visible') and (o.property('text') or o.objectName()):
   pt=o.mapToScene(QPointF(0,0));row={'name':o.objectName(),'text':str(o.property('text') or '')[:60],'x':pt.x(),'y':pt.y(),'w':o.width(),'h':o.height()}
   data.append(row)
 (out/(theme+'-'+name+'-geometry.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
deadline=time.monotonic()+12
while b._extension_runtime().view('echo')['status']!='connected' and time.monotonic()<deadline: _pump(app,.2)
_pump(app,.3)
print('INITIAL runtime',b._extension_runtime().view('echo'),flush=True)
def visual(item):
 yield item
 for child in item.childItems():yield from visual(child)
notes=[str(o.property('text')) for o in visual(w.contentItem()) if o.property('visible') and o.property('text') in ('Connected','Connection failed')]
shot('state-check')
print('VISIBLE list states',notes,flush=True);assert 'Connected' in notes and 'Connection failed' in notes
shot('list')
(out/(theme+'-fixture.json')).write_text(json.dumps({'registry':json.loads((fixture/'mcp.json').read_text()),'config':json.loads((fixture/'config.json').read_text()),'rows':b.extensionRows()},ensure_ascii=False,indent=2))
if len(sys.argv)>2 and sys.argv[2]=='lock':
 from mvvm.services.extension_settings import ExtensionSettings
 service=ExtensionSettings(s,v)
 service.update('mcp','echo',{'env':[{'key':'TOKEN','secret':True},{'key':'MODE','value':'test','secret':False}], 'enabled':False})
 b._check_extensions();_pump(app,.5)
 w.setProperty('page','chat');_pump(app,.2);w.setProperty('page','settings-extensions');_pump(app,.3)
 QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(580,487));_pump(app,.3);wheel(700,550);shot('lock')
 for o in visual(w.contentItem()):
  if o.property('visible') and o.property('name') and str(o.property('name')).startswith('M5 11h14'):
   point=o.mapToScene(QPointF(0,0));print('LOCK',point.x(),point.y(),o.width(),o.height(),flush=True)
 b._ext_runtime.close();b._ext_timer.stop();t.stop();w.close();e.deleteLater();_pump(app,.1)
 sys.exit(0)
QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(580,487));_pump(app,.5);shot('mcp-detail')
scroll=[o for o in w.findChildren(QObject,'extensionDetailScroll') if o.property('visible')][-1].property('contentItem')
before=scroll.property('contentY');wheel(700,550);after=scroll.property('contentY')
print('MCP detail wheel',before,'->',after,'height',scroll.property('contentHeight'),'view',scroll.property('height'),flush=True);assert 0 < after <= scroll.property('contentHeight')-scroll.property('height')+1;shot('mcp-bottom')
w.setProperty('page','chat');_pump(app,.2);w.setProperty('page','settings-extensions');_pump(app,.3)
QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(580,397));_pump(app,.3);shot('skill-detail')



# Perturb the renderer's text container only in the probe, never production.
textitem=next(o for o in visual(w.contentItem()) if 'Detailed instructions.' in str(o.property('text') or '') and o.property('readOnly'))
from PySide6.QtGui import QFont,QColor
base=textitem.y(); original_font=textitem.property('font')
fontrows=[]
for hint in [QFont.PreferDefaultHinting,QFont.PreferNoHinting,QFont.PreferVerticalHinting,QFont.PreferFullHinting]:
 font=QFont(original_font);font.setHintingPreference(hint);textitem.setProperty('font',font)
 for phase in [0,.5]:
  textitem.setY(base+phase);_pump(app,.25);shot('hint-'+str(hint.value)+'-phase-'+str(phase))
  fontrows.append({'hint':hint.value,'reported':textitem.property('font').hintingPreference().value,'phase':phase,'sceneY':textitem.mapToScene(QPointF(0,0)).y()})
textitem.setProperty('font',original_font);textitem.setY(base)
(out/(theme+'-font-settings.json')).write_text(json.dumps(fontrows,indent=2))
QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(600,343));_pump(app,.4);shot('roles-popup')
QTest.keyClick(w,Qt.Key_Escape);_pump(app,.2)
b.extensionAction('update','skill','alpha',json.dumps({'roles':None}))
w.setProperty('page','chat');_pump(app,.2);w.setProperty('page','settings-extensions');_pump(app,.3)
QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(580,397));_pump(app,.3);shot('all-roles')
QTest.mouseClick(w,Qt.LeftButton,Qt.NoModifier,QPoint(600,343));_pump(app,.4);shot('all-roles-popup')

# Move menu content and its background together via Popup y.
from PySide6.QtQml import QQmlProperty
popup=next(o for o in w.findChildren(QObject) if o.metaObject().className().startswith('Popup') and o.property('opened'))
assert popup.property('height') == 320
QTest.keyClick(w,Qt.Key_End);_pump(app,.3)
assert popup.property('contentItem').property('contentY') > 0
shot('menu-keyboard-end')
QTest.keyClick(w,Qt.Key_Home);_pump(app,.3)
assert popup.property('contentItem').property('contentY') == 0
print('MENU_CAP_AND_KEYBOARD_OK',flush=True)
background=popup.property('background')
shadows=[o for o in visual(w.contentItem()) if o.property('target') is not None and o.property('blur') is not None and o.property('visible')]
print('SHADOWS',[(o.metaObject().className(),o.property('radius'),o.property('blur')) for o in shadows],flush=True)
shadow=next(o for o in shadows if o.property('target').height()==320)
from PySide6.QtQml import QQmlProperty
target=shadow.property('target')
original_y=popup.property('y');original_radius=shadow.property('radius');original_width=QQmlProperty(target,'border.width').read()
for phase in [0,.5]:
 popup.setProperty('y',original_y+phase)
 for radius in [original_radius,0]:
  shadow.setProperty('radius',radius)
  for border in [original_width,0]:
   QQmlProperty(target,'border.width').write(border)
   # radius is not a production binding change: redraw the isolated probe canvas.
   canvas=next(c for c in shadow.childItems() if 'Canvas' in c.metaObject().className());canvas.requestPaint()
   _pump(app,.25);shot(f'shadow-phase-{phase}-radius-{radius}-border-{border}')
shadow.setProperty('radius',original_radius);QQmlProperty(target,'border.width').write(original_width);popup.setProperty('y',original_y)
_pump(app,.2);shot('shadow-baseline')
shadow.setProperty('visible',False);_pump(app,.25);shot('shadow-hidden')
(out/(theme+'-shadow-settings.json')).write_text(json.dumps({'radius':original_radius,'border':original_width,'blur':shadow.property('blur'),'offsetY':shadow.property('offsetY'),'color':shadow.property('color').name(QColor.HexArgb)},indent=2))
b._ext_runtime.close(); b._ext_timer.stop(); t.stop(); w.close(); e.deleteLater(); _pump(app,.1)
