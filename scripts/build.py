"""source/의 법령 원문(Markdown)을 앱 데이터(laws.json, meta.json)로 변환한다."""
import re,json,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
S=str(ROOT/'source')+'/'
L=[('act','act.md'),('decree','decree.md'),('rule','rule.md'),('std','std.md'),('sapa','sapa.md'),('sapad','sapad.md')]
def box(lines):
    rows=[];cur=None
    def seg(c):
        n=max(map(len,c))
        if len(c)>1 and n>1 and all(len(x)==n and all(x) for x in c): return [[x[i] for x in c] for i in range(n)]
        return [[' '.join(x for x in k if x) for k in c]]
    for s in lines:
        s=s.strip()
        if s[0] in '┌├└':
            if cur: rows+=seg(cur)
            cur=None
        elif s[0]=='│':
            c=[x.strip() for x in s.strip('│').split('│')]
            if not any(c): continue
            if cur is None: cur=[[] for _ in c]
            for i,x in enumerate(c):
                if i<len(cur): cur[i].append(x)
                else: cur.append([x])
    if cur: rows+=seg(cur)
    return rows
def body(t):
    out=[];b=[]
    def flush():
        nonlocal b
        if b: out.append(['t',box(b)]); b=[]
    for raw in t.split('\n'):
        s=raw.strip()
        if not s or s.startswith('</img') or re.match(r'\*\*제\d+속',s): continue
        if '<img' in s:
            if not (out and out[-1]==['i','']): out.append(['i',''])
            s=re.sub(r'<img[^>]*>|</img>','',s).strip()
            if not s: continue
        if s[0] in '┌├└│': b.append(s); continue
        flush()
        s=re.sub(r'\*\*([①-⑳㉑-㉟]+)\*\*',r'\1',s); s=re.sub(r'(?<=[\w가-힣])\\\.','.',s).replace('\\','')
        lv=0 if s[0] in '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕' else (1 if re.match(r'\d+(의\d+)?\. ',s) else 2 if re.match(r'[가-힣](의\d+)?\. ',s) else 3 if re.match(r'\d+\) |[가-힣]\) ',s) else 0)
        out.append([lv,s])
    flush(); return out
def parse(f):
    t=open(S+f,encoding='utf8').read(); head,t=t.split('\n---\n',1)
    t=re.split(r'\n(?:## )?부칙',t)[0]
    st={};res=collections.OrderedDict()
    for m in re.finditer(r'^(#+) (.+?)\n(.*?)(?=^#+ |\Z)',t,re.S|re.M):
        n=len(m[1]);a=re.match(r'제(\d+)조(?:의(\d+))?\s*(?:\((.*)\))?\s*$',m[2])
        if n==5 and a:
            res[a[1]+('-'+a[2] if a[2] else '')]={'n':'제%s조'%a[1]+('의'+a[2] if a[2] else ''),'t':a[3] or '','p':' › '.join(st[k] for k in sorted(st)),'b':body(m[3])}
        else:
            if n==5: print('??',f,m[2]); continue
            if re.match(r'제\d+(편|장|절|관)',m[2]):
                st={k:v for k,v in st.items() if k<n}; st[n]=re.sub(r'\s*<.*?>','',m[2])
    att=re.findall(r"별표번호: '(\d+)'\n\s+별표가지번호: '(\d+)'\n\s+별표구분: '?([^'\s]+)'?\n\s+제목: (.*?)\n\s+파일링크: '?([^'\s]*)'?\n(?:\s+PDF링크: '?([^'\s]*)'?)?",head,re.S)
    return res,att
R=[];D={}
for k,f in L: D[k]=parse(f)
import glob,os
META=[dict(id='act',s='산업안전보건법',g='act',v='시행 2026-12-08 · 법률 제21534호 (제70조·제84조·제117조는 이후 개정분 반영)'),dict(id='decree',s='시행령',g='decree',v='시행 2026-12-08 · 대통령령 제36905호'),dict(id='rule',s='시행규칙',g='rule',v='시행 2026-12-08 · 고용노동부령 제490호'),dict(id='std',s='안전보건규칙',g='std',v='시행 2026-03-02 · 최근 개정 고용노동부령 제454호(2025-12-01)'),dict(id='sapa',s='중대재해처벌법',g='sapa',v='시행 2022-01-27 · 법률 제17907호'),dict(id='sapad',s='중대재해처벌법 시행령',g='sapa',v='시행 2025-10-01 · 대통령령 제35805호')]
for m,n in zip(META,['산업안전보건법','산업안전보건법 시행령','산업안전보건법 시행규칙','산업안전보건기준에 관한 규칙','중대재해 처벌 등에 관한 법률','중대재해 처벌 등에 관한 법률 시행령']): m['n']=n; m['u']='https://www.law.go.kr/법령/'+n.replace(' ','')
for i,f in enumerate(sorted(glob.glob(S+'notices/*.md'))):
    k='n%02d'%(i+1); nm=os.path.basename(f)[:-3]; h=open(f,encoding='utf8').read()
    q=lambda x:re.search(x+r": '?([^'\n]+)",h)[1]
    META.append(dict(id=k,n=nm,s=nm,g='notice',u=q('\n출처'),v='시행 %s · 고용노동부고시 제%s호'%(q('시행일자'),q('발령번호')))); L.append((k,'notices/'+nm+'.md')); D[k]=parse('notices/'+nm+'.md')
n1=parse('act_2701.md')[0]; n4=parse('act_2704.md')[0]
for a in('70','84'): D['act'][0][a]=n4[a]
D['act'][0]['117']=n1['117']
def rec(l,k,x,**e): return dict(id=l+'-'+k,l=l,**x,**e)
for l,_ in L:
    for k,x in D[l][0].items(): R.append(rec(l,k,x))
eff={'33':'2027-01-08','31-2':'2027-01-08','7':'2027-01-28','7-2':'2027-01-28','158-2':'2027-01-28','72':'2027-10-28'}
cur=D['act'][0]; same=lambda a,b:json.dumps(a['b'])==json.dumps(b['b']) and a['t']==b['t']
for k,x in n4.items():
    if k in cur and same(cur[k],x): continue
    R.append(dict(rec('act',k,x,e=eff.get(k,'2027-04-28')),id='actn-'+k))
R.append(dict(rec('act','175',n1['175'],e='2027-01-08'),id='actm-175'))
print('future',[(r['id'],r['e'],r['t']) for r in R if 'e' in r])
for l,_ in L:
    for a,b,kind,t,h,p in D[l][1]:
        t=re.sub(r"\s+",' ',t).strip().strip("'\""); no=str(int(a))+('-'+str(int(b)) if int(b) else '')
        x=dict(id=l+('-b' if kind=='별표' else '-f')+no,l=l,n=('별표 ' if kind=='별표' else '별지 제' if kind in('서식','별지') else kind+' ')+str(int(a))+('호' if kind in('서식','별지') else '')+('의'+str(int(b)) if int(b) else '')+('서식' if kind in('서식','별지') else ''),t=t,p='',b=[],u=p or h)
        if x['id']=='decree-b35': x['x']='제4호머목의2부터 머목의6까지는 상시 50명 이상 사업장(건설업은 공사금액 50억원 이상) 2027-01-01, 그 미만은 2028-01-01부터 시행'
        if int(a)==0: x['n']=kind
        while x['id'] in {r['id'] for r in R}: x['id']+='x'
        R.append(x)
ids={r['id'] for r in R}; assert len(ids)==len(R),[k for k,v in collections.Counter(r['id'] for r in R).items() if v>1]
NM={'산업안전보건법':'act','산업안전보건법 시행령':'decree','산업안전보건법 시행규칙':'rule','산업안전보건기준에 관한 규칙':'std','중대재해 처벌 등에 관한 법률':'sapa','중대재해 처벌 등에 관한 법률 시행령':'sapad'}
NM={k.replace(' ',''):v for k,v in NM.items()}
order={l:list(D[l][0]) for l,_ in L}
def refs(r):
    s='\n'.join(x[1] for x in r['b'] if x[0] not in('t','i')) if r['b'] else r['t']
    s=re.sub(r'<[^>]*>','',s); out=[];ctx=None;end=-1;pk=None
    for m in re.finditer(r'제(\d+)조(?:의(\d+))?',s):
        gap=s[end:m.start()] if end>=0 else None; pre=s[max(0,m.start()-40):m.start()]
        k=m[1]+('-'+m[2] if m[2] else '')
        if gap is not None and re.fullmatch(r'(제\d+(항|호)(의\d+)?|[가-하]목|[ㆍ,\s]|및|와|과|또는|부터|까지|각 호)*',gap): pass
        else:
            q=re.search(r'「([^」]+)」\s*$',pre)
            if q: ctx=NM.get(re.sub(r'\s','',q[1]),'')
            elif re.search(r'(같은 (법|영|규칙)( 시행령| 시행규칙)?|개정법률|부칙|종전의 .{0,12}|법률)\s*$',pre): ctx=''
            elif re.search(r'(?<![가-힣])법\s*$',pre): ctx='sapa' if r['l']=='sapad' else 'act'
            elif re.search(r'(?<![가-힣])영\s*$',pre): ctx='decree'
            elif r['l'][0]=='n' and re.search(r'(?<![가-힣])규칙\s*$',pre): ctx='rule'
            elif re.search(r'안전보건규칙\s*$',pre): ctx='std'
            else: ctx=r['l']
        if ctx and k in D[ctx][0]:
            if gap and '부터' in gap and pk and pk in order[ctx]:
                o=order[ctx];i,j=o.index(pk),o.index(k)
                out+= [ctx+'-'+z for z in o[i:j+1]] if 0<j-i<60 else []
            out.append(ctx+'-'+k); pk=k
        else: pk=None
        end=m.end()
    return [x for x in dict.fromkeys(out) if x!=r['id']]
for r in R:
    z=refs(r)
    if z: r['r']=z
with open(ROOT/'laws.json','w',encoding='utf8') as f:
    f.write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R)+'\n]')
json.dump(META,open(ROOT/'meta.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
print(collections.Counter((r['l'],'부속' if 'u' in r else '예정' if 'e' in r else '조문') for r in R))
