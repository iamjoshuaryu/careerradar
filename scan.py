import json, urllib.request, concurrent.futures, datetime, pathlib, re
ROOT=pathlib.Path(__file__).parent
boards=json.loads((ROOT/'boards.json').read_text())
def fetch(b):
 p,s=b['provider'],b['slug']; urls={'greenhouse':f'https://boards-api.greenhouse.io/v1/boards/{s}/jobs?content=true','lever':f'https://api.lever.co/v0/postings/{s}?mode=json','ashby':f'https://api.ashbyhq.com/posting-api/job-board/{s}'}
 try:
  with urllib.request.urlopen(urllib.request.Request(urls[p],headers={"User-Agent":"CareerRadar/0.2","Accept":"application/json"}),timeout=20) as r: d=json.load(r)
  rows=d if p=='lever' else d['jobs']; out=[]
  for j in rows:
   title=j.get('title',j.get('text','')); loc=j.get('location',''); loc=loc.get('name','') if isinstance(loc,dict) else loc
   loc=loc or j.get('categories',{}).get('location',''); desc=j.get('content') or j.get('descriptionPlain') or j.get('description') or ''
   if not re.search(r'design|art director|creative director|creative lead',title,re.I): continue
   if re.search(r'\b(product|ux|ui|industrial|mechanical|electrical|hardware|interior|instructional|systems?|chip|circuit) design(er|ers| lead| manager)?\b|design recruiter|design engineer|design verification|user experience',title,re.I) and not re.search(r'brand|marketing|graphic|visual|creative|production|web presence',title,re.I): continue
   url=j.get('absolute_url') or j.get('hostedUrl') or j.get('jobUrl');
   if not url: continue
   out.append(dict(id=p+':'+s+':'+str(j.get('id') or url),company=b['name'],title=title,location=loc,url=url,description=re.sub('<[^>]+>',' ',desc),source=p,posted=j.get('publishedAt') or (datetime.datetime.fromtimestamp(j['createdAt']/1000,datetime.timezone.utc).isoformat() if j.get('createdAt') else None),updated=j.get('updated_at'),employment=j.get('employmentType') or j.get('categories',{}).get('commitment',''),remote=j.get('isRemote',False)))
  return b,out,None
 except Exception as e:return b,[],str(e)
path=ROOT/'jobs.json'; old=json.loads(path.read_text()) if path.exists() else {'jobs':[]}; prev={j['id']:j for j in old['jobs']}; now=datetime.datetime.now(datetime.timezone.utc).isoformat(); jobs=[]; errors=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for b,rows,err in pool.map(fetch,boards):
  if err:
   errors.append({'board':b,'error':err}); jobs.extend(dict(j,stale=True) for j in prev.values() if j['source']==b['provider'] and j['company']==b['name']); continue
  for j in rows:j['firstSeen']=prev.get(j['id'],{}).get('firstSeen',now); jobs.append(j)
path.write_text(json.dumps({'scannedAt':now,'errors':errors,'jobs':jobs},indent=2)); print(len(jobs),'jobs;',len(errors),'failed boards')
