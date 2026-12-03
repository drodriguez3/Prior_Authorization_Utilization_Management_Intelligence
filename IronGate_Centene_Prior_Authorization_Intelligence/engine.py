import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,brier_score_loss
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
PROCEDURES=['Imaging','Physical therapy','Specialist visit','Outpatient surgery','Home health']+[f'Procedure group {i:02}' for i in range(6,26)]
FIELDS=['request_id','procedure','documents_received','referral_present','clinical_summary_present']
FEATURES=['documents_received','referral_present','clinical_summary_present','queue_size','urgent','complexity']
def generate(n=300000):
 r=np.random.default_rng(42); day=r.integers(0,730,n); p=r.integers(0,25,n); docs=r.integers(0,5,n); ref=r.binomial(1,.8,n); summary=r.binomial(1,.75,n); queue=r.poisson(35,n); urgent=r.binomial(1,.12,n); complexity=r.integers(1,5,n)
 rework=r.binomial(1,1/(1+np.exp(-(-.5-.55*docs-1.1*ref-1.2*summary+.65*complexity))))
 deadline=np.where(urgent,24,120); hours=np.maximum(1,15+queue*1.4+complexity*12+rework*65-urgent*45+r.normal(0,25,n)); delay=(hours>deadline).astype(int)
 d=pd.DataFrame(dict(request_id=np.arange(1,n+1),member_id=r.integers(1,100001,n),provider_id=r.integers(1,2501,n),plan=[f'Plan {i:02}' for i in r.integers(1,16,n)],procedure=np.array(PROCEDURES)[p],date=pd.Timestamp('2024-01-01')+pd.to_timedelta(day,unit='D'),documents_received=docs,referral_present=ref,clinical_summary_present=summary,queue_size=queue,urgent=urgent,complexity=complexity,deadline_hours=deadline,processing_hours=hours,delay=delay,rework=rework))
 return d.sort_values('date').reset_index(drop=True)
def train(d):
 cutoff=d.date.min()+pd.Timedelta(days=550); a=d[d.date<cutoff-pd.Timedelta(days=30)]; b=d[d.date>=cutoff].copy(); metrics=[]
 for target in ['delay','rework']:
  m=LogisticRegression(max_iter=300).fit(a[FEATURES],a[target]); pred=m.predict_proba(b[FEATURES])[:,1]; b[target+'_risk']=pred; base=brier_score_loss(b[target],np.full(len(b),a[target].mean())); score=brier_score_loss(b[target],pred); metrics.append(dict(target=target,train=len(a),test=len(b),auc=roc_auc_score(b[target],pred),baseline_brier=base,model_brier=score))
 return b,pd.DataFrame(metrics)
def policies():
 return pd.DataFrame([dict(id=f'DEMO-{i+1:02}-{j+1}',procedure=p,text=f'Fictional {p} administrative checklist. '+('Record referral status and clinical summary presence. Flag absent fields for staff verification; never infer medical necessity.' if j==0 else 'Track receipt time, assigned reviewer and applicable verified deadline. Escalate imminent delays to staff; missing documents do not justify denial.')) for i,p in enumerate(PROCEDURES) for j in range(2)])
def search(q):
 p=policies(); v=TfidfVectorizer(); x=v.fit_transform(p.text); s=cosine_similarity(v.transform([q]),x)[0]; return p.assign(score=s).query('score > 0').sort_values('score',ascending=False).head(3)
def extract(text):
 return {k:(m.group(1).strip() if (m:=re.search(r'^'+k+r'\s*:\s*(.+)$',text,re.M|re.I)) else 'Not found') for k in FIELDS}
def analytics(d,q):
 q=q.lower(); group=next((g for key,g in [('provider','provider_id'),('procedure','procedure'),('plan','plan'),('month','month')] if key in q),None)
 if group is None: return None
 x=d.assign(month=d.date.dt.strftime('%Y-%m')); return x.groupby(group).agg(requests=('request_id','size'),delay_rate=('delay','mean'),rework_rate=('rework','mean'),mean_hours=('processing_hours','mean')).sort_values('requests',ascending=False).head(100)
