from pathlib import Path
import json

root=Path(__file__).resolve().parents[2]
path=root/'postman'/'VisuLingo.postman_collection.json'
data=json.loads(path.read_text(encoding='utf-8-sig'))
flow=next(x for x in data['item'] if x['name'].startswith('Flow 4'))
items=flow['item']

def set_tests(item, lines):
    item['event']=[e for e in item.get('event',[]) if e.get('listen')!='test']
    item['event'].append({'listen':'test','script':{'type':'text/javascript','exec':lines}})

set_tests(items[0],[
"pm.test('HTTP 200 OK', function () { pm.response.to.have.status(200); });",
"pm.test('Response JSON có mảng moments', function () { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); pm.expect(pm.response.json().moments).to.be.an('array'); });",
"if (pm.response.code === 200 && pm.response.json().moments.length > 0) pm.environment.set('momentId', pm.response.json().moments[0].id);"
])
set_tests(items[1],[
"pm.test('HTTP 201 Created', function () { pm.response.to.have.status(201); });",
"pm.test('Response JSON có moment và id', function () { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); pm.expect(pm.response.json().moment.id).to.be.a('string').and.not.empty; });",
"if (pm.response.code === 201 && pm.response.json().moment?.id) pm.environment.set('momentId', pm.response.json().moment.id);"
])
set_tests(items[2],[
"pm.test('HTTP 200 OK', function () { pm.response.to.have.status(200); });",
"pm.test('Response JSON có bộ đếm cảm xúc', function () { const body=pm.response.json(); pm.expect(body).to.have.property('reactions'); pm.expect(body.reactions).to.have.property('fire'); pm.expect(body.reactions).to.have.property('heart'); });"
])
set_tests(items[3],[
"pm.test('HTTP 201 Created', function () { pm.response.to.have.status(201); });",
"pm.test('Response JSON có comment', function () { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); pm.expect(pm.response.json()).to.have.property('comment'); });"
])
set_tests(items[4],[
"pm.test('HTTP 200 OK', function () { pm.response.to.have.status(200); });",
"pm.test('Response JSON xác nhận xóa', function () { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); pm.expect(pm.response.json().success).to.eql(true); });"
])

def request(name, method, url, body, status, tests, auth='noauth'):
    r={'method':method,'header':[],'url':{'raw':url,'host':['{{baseUrl}}'],'path':['api','moments']}}
    if auth=='noauth': r['auth']={'type':'noauth'}
    else: r['auth']={'type':'bearer','bearer':[{'key':'token','value':'{{userToken}}','type':'string'}]}
    if body is not None:
        r['header']=[{'key':'Content-Type','value':'application/json'}]
        r['body']={'mode':'raw','raw':json.dumps(body,ensure_ascii=False,indent=2),'options':{'raw':{'language':'json'}}}
    return {'name':name,'request':r,'event':[{'listen':'test','script':{'type':'text/javascript','exec':tests}}]}

items.extend([
request('Create Moment - Missing imageUrl (400)', 'POST','{{baseUrl}}/api/moments',{'authorName':'Tester KCPM - negative case','caption':'Thiếu ảnh','tagThemeId':'classic','vocabTags':[]},400,[
"pm.test('HTTP 400 Bad Request', function () { pm.response.to.have.status(400); });",
"pm.test('Error response is JSON with message', function () { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); const body=pm.response.json(); pm.expect(body.message || body.error || body.code).to.be.ok; });"
],auth='bearer'),
request('Add Comment - Empty text (400)', 'POST','{{baseUrl}}/api/moments/{{momentId}}/comments',{'authorName':'Tester KCPM - negative case','text':''},400,[
"pm.test('HTTP 400 Bad Request', function () { pm.response.to.have.status(400); });",
"pm.test('Error response is JSON with message', function () { pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json'); const body=pm.response.json(); pm.expect(body.message || body.error || body.code).to.be.ok; });"
])
])
for item in items:
    for event in item.get('event',[]):
        if event.get('listen')=='test':
            assert event['script']['exec'] and all('pm.test(' in line or line.startswith(('if (','    pm.','}')) for line in event['script']['exec'])
path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Flow 4 requests:',len(items),'with pm.test coverage; 2 negative requests added')
