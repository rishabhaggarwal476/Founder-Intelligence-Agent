"""Stand-ins for Claude, storage, downloads, Google Drive and linked Artifacts, shared by the page tests.
They return fixed answers. They prove how the page behaves, not the quality of live research or that a live service works."""
import json, pathlib
JS = r"""
(()=>{const OPT=__OPT__,CASE=__CASE__,wait=ms=>new Promise(r=>setTimeout(r,ms));window.__calls=[];window.__saved=[];window.__drive={files:[],calls:[],fail:{},n:0};
const all=()=>JSON.parse(localStorage.getItem('mine')||'{}'),put=o=>localStorage.setItem('mine',JSON.stringify(o));
const db={doc:p=>({get:async()=>{const v=all()[p];return {exists:v!==undefined,data:()=>Object.freeze(v)}},set:async v=>{await wait(2);if(OPT.failSave)throw {code:'x'};const o=all();o[p]=v;put(o)},delete:async()=>{await wait(2);if(window.__failDel&&p.includes(window.__failDel))throw {code:'x'};const o=all();delete o[p];put(o)}}),collection:c=>({get:async()=>{if(OPT.failLoad)throw {code:'unavailable'};return {docs:Object.entries(all()).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.slice(c.length+1),data:()=>Object.freeze(v)}))}}})};
const sample=async()=>({text:''});sample.limits=async()=>({maxPromptBytes:262144,webSearch:!OPT.noWeb,images:{maxCount:5,mediaTypes:['image/png']}});
sample.json=async(p,o={})=>{window.__calls.push({p,web:!!o.webSearch,images:(o.images||[]).length});await wait(OPT.slow||10);if(o.signal&&o.signal.aborted&&!OPT.lateResult)throw {code:'cancelled'};if(OPT.deny)throw {code:'not_granted'};const n=JSON.parse(JSON.stringify(CASE));
 if(p.startsWith('Read all'))return {company:OPT.nameOnly?'':OPT.company||n.company,founder:OPT.nameOnly?'Sam Example':n.founder,candidates:OPT.conflict?[{name:'Tara Example',detail:'Larkfield',company:'Larkfield Sensors',person:'Tara Example'},{name:'Other Example',detail:'Northfield',company:'Northfield',person:'Other Example'}]:[],facts:[],publicTopics:['compressed air leak detection'],imageText:['Text from image']};
 if(/^Today is/.test(p))return OPT.nameOnly&&!p.includes('"only"')?{people:[{person:'Sam Example',company:'Alpha Example',detail:'Pune'},{person:'Sam Example',company:'Beta Example',detail:'Chennai'}],findings:[],sources:[]}:{people:[],findings:[{topic:'x',finding:'y',url:'https://example.com/a',date:'2026'}],sources:[{title:'<img src=x onerror=window.__xss=1>',url:'https://example.com/a',date:'2026'},{title:'bad',url:'javascript:alert(1)',date:''}]};
 const web=(p.match(/"id":"(S\d+)","title":"<img/)||[])[1];
 if(p.startsWith('Write the first'))return {...n.meta,company:OPT.nameOnly?'Beta Example':OPT.company||n.company,founder:OPT.nameOnly?'Sam Example':n.founder,oneLiner:n.oneLiner+(web?` New finding. [${web}]`:''),recommendation:n.recommendation,outreach:n.outreach,sections:n.sections,claims:n.claims,gaps:n.gaps};
 if(p.startsWith('Write the second')){const m=JSON.parse((p.match(/already has these questions: (\[.*?\])\. In "mine"/)||[,'[]'])[1]),q=n.questions.filter(k=>k.by!=='Investor');return {questions:(OPT.nine?q.slice(0,8):q).map(({by,...k})=>k),priorityTopics:n.priorityTopics,redFlags:n.redFlags,evidenceRequests:n.evidenceRequests,mine:m.map((k,i)=>i===1?{id:k.id,merged:k.text.replace(/\?$/,'')+', and who confirmed it?',topic:'merged point',why:'Joined with a gap in the note.',credible:'A name.',diligence:'No name.'}:i===0?{id:k.id,answer:'One site pays 40,000 rupees a month.',source:'S1',followUp:'What would make that site stop paying?',why:'Tests demand.',credible:'A contract.',diligence:'No contract.'}:{id:k.id}),nextSteps:[{text:'Ask for the visit log before a second call.',why:'It shows the service cost.'},{text:'Speak to one paying site.',why:''}]}}
 if(p.startsWith('Fix only'))return {questions:[...n.questions.filter(k=>k.by!=='Investor'),{q:'What would you build first with new money?',why:'Use of funds.',credible:'One item.',diligence:'Many items.'}],priorityTopics:n.priorityTopics};throw {code:'upstream_error'}};
const downloads={save:async({filename,data})=>{if(OPT.decline)throw {code:'declined'};const u=new Uint8Array(data);let s='';for(const b of u)s+=String.fromCharCode(b);window.__saved.push([filename,btoa(s)]);return {status:'saved'}}};
const D=window.__drive,F='application/vnd.google-apps.folder';D.files.push({id:'root-folder-0001',title:'Founder reports',mimeType:F,parentId:''},{id:'plain-file-000001',title:'Notes',mimeType:'text/plain',parentId:''});
const S=(props)=>({name:'',description:"query uses title = 'x' and parentId = 'id'",inputSchema:{type:'object',properties:Object.fromEntries(props.map(k=>[k,{type:'string'}]))}});
const mcp={listTools:async()=>({servers:OPT.drive?[{server:'Google Drive',authStatus:OPT.drive==='reauth'?'needs_reauth':'connected',tools:['create_file','search_files','get_file_metadata'].map(name=>({name,description:''}))}]:[],fileArgs:OPT.fileArgs!==false}),
 describeTool:async(s,t)=>S({create_file:['title','parentId','contentMimeType','base64Content','textContent','disableConversionToGoogleType'],search_files:['query','pageSize'],get_file_metadata:['fileId']}[t]),
 callTool:async(s,t,i)=>{D.calls.push([t,i.title||i.query||i.fileId,i]);if(D.deny||OPT.drive==='deny')throw {code:'approval_required',message:''};await wait(2);const pay=o=>({payload:o,content:[]});
  if(t==='get_file_metadata'){const f=D.files.find(k=>k.id===i.fileId);if(!f)throw {code:'tool_error',message:'not found'};return pay({...f,viewUrl:'https://drive.google.com/file/d/'+f.id})}
  if(t==='search_files'){const g=k=>(i.query.match(new RegExp(k+" = '((?:[^'\\\\]|\\\\.)*)'"))||[])[1],ti=g('title'),pa=g('parentId'),mi=g('mimeType');return pay({files:D.files.filter(f=>(!ti||f.title===ti.replace(/\\(.)/g,'$1'))&&(!pa||f.parentId===pa)&&(!mi||f.mimeType===mi))})}
  for(const k of Object.keys(D.fail))if(i.title.endsWith(k)&&D.fail[k]-->0)throw {code:'upstream_error',message:'Drive timed out'};const f={id:'file-'+(++D.n)+'-aaaaaaaa',title:i.title,mimeType:i.contentMimeType,parentId:i.parentId};D.files.push(f);return pay(f)}};
if(!OPT.bare)window.claude={use:async n=>({db:OPT.noDb?null:db,sample:OPT.noAi?null:sample,downloads:OPT.noDl?null:downloads,mcp,user:{isOwner:async()=>true}})[n]||null}})();
"""
def script(case, **opt): return JS.replace("__OPT__", json.dumps(opt)).replace("__CASE__", json.dumps(case))
def seed(data): return "if(!sessionStorage.getItem('seeded')){sessionStorage.setItem('seeded','1');localStorage.clear();localStorage.setItem('mine'," + json.dumps(json.dumps(data)) + ")}"
def opener(browser, root, errs, base=None):
    case = json.loads((root/"assets/example/example.case.json").read_text())
    def page(size=(1440, 900), data=None, **opt):
        c = browser.new_context(viewport={"width": size[0], "height": size[1]}); p = c.new_page(); p.set_default_timeout(8000); p.on("pageerror", lambda e: errs.append(str(e)))
        html = (base or root/"assets/workspace.html").read_text()
        p.route("**/*", lambda r: r.fulfill(body=html, content_type="text/html") if r.request.url == "https://workspace.test/" else r.continue_() if r.request.url.startswith(("blob:", "data:")) else r.abort())
        p.add_init_script(seed(data or {})); p.add_init_script(script(case, **opt)); p.goto("https://workspace.test/"); p.wait_for_function("window.__fpReady", timeout=20000); return p
    return page, case
def store(p): return p.evaluate("JSON.parse(localStorage.getItem('mine')||'{}')")
def live(p): return {k: v for k, v in store(p).items() if not k.startswith(("demospace/", "audit/"))}
def member(p, name="Maya Example"):
    p.click("#runby"); p.click(".combopop .add"); p.fill("#m-name", name); p.click("dialog >> text=Add member"); p.wait_for_selector("dialog", state="detached")
def basics(p, name="Maya Example", source="Direct outreach"):
    p.click("#newbtn"); member(p, name); p.select_option("#source", source)
