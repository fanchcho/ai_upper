# 中文维护说明：实现 server 对应的产品渲染或验证职责；边界见下方模块说明。
import json,sys
TOOLS=[{'name':'echo','description':'Echo input'}, {'name':'read_file','description':'Read a file from the workspace and return the complete contents with line numbers for review.'}, {'name':'list_files','description':'List workspace files'}]
for line in sys.stdin:
 r=json.loads(line)
 if 'id' not in r: continue
 result={'protocolVersion':'2025-06-18','capabilities':{},'serverInfo':{'name':'layout-fixture','version':'1'}} if r['method']=='initialize' else {'tools':[dict(t,inputSchema={'type':'object'}) for t in TOOLS]} if r['method']=='tools/list' else {}
 print(json.dumps({'jsonrpc':'2.0','id':r['id'],'result':result}),flush=True)
