# 저장소 루트에서 `python3 -m http.server 8000` 실행 후: python3 tests/smoke.py
from playwright.sync_api import sync_playwright
STUB='''window.claude={use:async n=>{ if(n==='sample'){const s=async()=>({text:''});s.json=async p=>{ if(p.includes('문자열 배열'))return ['밀폐공간','적정공기']; if(p.includes('위험성평가표 초안'))return [{work:'탱크',hazard:'산소결핍 질식',measure:'농도 측정',refs:[p.match(/<조문>\\n\\[([\\w-]+)\\]/g).pop().match(/\\[([\\w-]+)/)[1],'std-9999']}];window.P=p;return {summary:'요약',duties:[{text:'측정한다',refs:['std-619-2','bad-1']},{text:'근거없음',refs:['bad']}],penalties:[{text:'벌칙',refs:['act-168']}],notes:[],missing:''}};return s}
 if(n==='db'){const m=window.DB={};return {collection:c=>({get:async()=>({docs:[]}),doc:k=>({set:async v=>{m[k]=v},delete:async()=>{delete m[k]}})})}} if(n==='user')return{id:async()=>'u1'}; if(n==='downloads')return{save:async f=>{window.DLF=f.filename;window.DLT=await f.data.text()}}; return null}}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':1280,'height':850}); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
    pg.add_init_script(STUB); U='http://localhost:8000/index.html'; pg.goto(U); pg.wait_for_selector('.topics'); pg.wait_for_timeout(500)
    def s(q):
        pg.fill('#q',q); pg.click('#f button:not([type=button])'); pg.wait_for_timeout(250)
        print(q,'|',pg.inner_text('#info h3') if pg.query_selector('#info h3') else '-','|',[x.replace('\n',' ')[:38] for x in pg.locator('.hit b').all_inner_texts()[:5]])
    for q in ['밀폐공간','족장','신호수','LOTO','규칙 제619조','기준규칙 619조의2','제38조','고소작업대 추락','MSDS 교육','충전전로','샤클','위험성평가','없는단어임','화재감시자','도장 환기','과태료','줄걸이','사상','고소차','TBM','원청','귀마개']: s(q)
    s('밀폐공간')
    pg.goto(U+'#act-38'); pg.wait_for_timeout(900); print(pg.inner_text('#right')[:1500])
    pg.goto(U+'#actn-168'); pg.wait_for_timeout(900); print('chg',pg.locator('.chg').count()); 
    pg.evaluate("location.hash='std-619-2'"); pg.wait_for_timeout(300); pg.click('#fav'); pg.evaluate("location.hash='std-321'"); pg.wait_for_timeout(300); pg.click('#fav')
    pg.click('[data-v=saved]'); pg.wait_for_timeout(300); pg.fill('[data-m]','3도크'); pg.click('#mkc'); pg.wait_for_timeout(500); pg.select_option('#x_0_r','적합'); print(pg.inner_text('#tally')); pg.click('#csv'); pg.wait_for_timeout(300); print(pg.evaluate('[DLF,DLT.slice(0,500)]')); 
    pg.click('[data-v=saved]'); pg.wait_for_timeout(200); pg.click('#mkr'); pg.wait_for_timeout(500); pg.select_option('#x_0_p','3'); pg.select_option('#x_0_v','4'); print('risk',pg.inner_text('#x_0_k'),pg.inner_text('#dt tbody')); pg.wait_for_timeout(700); print(pg.evaluate('Object.keys(DB)'))
    pg.click('[data-v=search]'); pg.fill('#q','탱크 안에서 작업할 때 무엇을 측정해야 하나'); pg.click('#ask'); pg.wait_for_timeout(700); print(pg.inner_text('#right')); print(len(pg.evaluate('P')), pg.evaluate("P.match(/^\\[[\\w-]+\\]/gm).join(' ')"))
    m=b.new_page(viewport={'width':380,'height':800}); m.on('pageerror',lambda e:er.append('m '+str(e))); m.goto(U); m.wait_for_selector('.topics'); m.fill('#q','비계'); m.keyboard.press('Enter'); m.wait_for_timeout(400); m.click('.hit'); m.wait_for_timeout(300); m.click('#fav'); m.click('#back'); m.wait_for_timeout(200); m.click('[data-v=saved]'); m.wait_for_timeout(200); m.click('#mkc'); m.wait_for_timeout(300); print('sw',m.evaluate('document.documentElement.scrollWidth'))
    print('ERR',er[:8]); b.close()
