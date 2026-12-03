import streamlit as st
from engine import *
st.set_page_config(page_title='IronGate | Centene authorization intelligence',layout='wide')
@st.cache_data
def load():
 d=generate(); b,m=train(d); return d,b,m
d,b,m=load()
st.title('Prior Authorization & Utilization Management Intelligence')
st.caption('Prepared for Centene | IronGate Data Solutions LLC | Independent synthetic demonstration')
st.info('Administrative support only. No coverage or medical necessity decisions. Fictional policies and deadlines; no live Snowflake connection.')
plan=st.sidebar.selectbox('Health plan',['All']+sorted(d.plan.unique())); x=d if plan=='All' else d[d.plan==plan]; y=b if plan=='All' else b[b.plan==plan]
page=st.sidebar.radio('Workspace',['Executive Overview','Ask Your Data','Ask Your Knowledge','Document Processing','Authorization Review','Predictive Intelligence','Utilization Copilot','Technology & Value'])
if page=='Executive Overview':
 a,c,e,f=st.columns(4); a.metric('Requests',f'{len(x):,}'); c.metric('Deadline misses',f'{x.delay.mean():.1%}'); e.metric('Documentation rework',f'{x.rework.mean():.1%}'); f.metric('Mean processing hours',f'{x.processing_hours.mean():.1f}'); st.line_chart(x.groupby(x.date.dt.to_period('M').astype(str))[['delay','rework']].mean()); st.dataframe(analytics(x,'procedure'))
elif page=='Ask Your Data':
 q=st.text_input('Ask about plans, providers, procedures or months','Compare delay rates by plan'); result=analytics(x,q); st.dataframe(result) if result is not None else st.warning('Supported groupings: plan, provider, procedure, month.')
elif page=='Ask Your Knowledge':
 q=st.text_input('Search fictional policy documents','Imaging referral'); st.dataframe(search(q),hide_index=True)
elif page in ['Document Processing','Authorization Review']:
 row=x.iloc[0]; default='\n'.join(f'{k}: {row[k]}' for k in FIELDS); text=st.text_area('Synthetic text form only — do not enter real patient data',default,height=200); fields=extract(text); st.json(fields); st.write('Staff verification checklist:',[k for k,v in fields.items() if v in ['Not found','0','False']]); st.dataframe(search(fields['procedure']+' referral clinical summary'),hide_index=True)
elif page=='Predictive Intelligence':
 st.dataframe(m,hide_index=True); target=st.selectbox('Administrative risk',['delay','rework']); threshold=st.slider('Risk threshold',0.,1.,.5); queue=y[y[target+'_risk']>=threshold].sort_values(target+'_risk',ascending=False); cols=['request_id','plan','procedure','urgent',target+'_risk']; st.metric('Historical holdout review candidates',len(queue)); st.dataframe(queue[cols].head(500),hide_index=True); st.download_button('Export review queue',queue[cols].to_csv(index=False),'review.csv')
elif page=='Utilization Copilot':
 q=st.text_input('Ask about administrative performance and policy','Compare procedures and imaging referral requirements'); result=analytics(x,q); st.dataframe(result) if result is not None else st.write('Try a supported grouping: plan, provider, procedure or month.'); st.dataframe(search(q),hide_index=True); st.write('Historical high delay risk count:',int((y.delay_risk>=.5).sum())); st.caption('Deterministic orchestration; not an LLM.')
else:
 st.header('Bring AI to your data. Not your data to AI.'); st.write('Save time. Reduce costs. Minimize security risks.'); st.table(pd.DataFrame({'Demo':['Grouped analytics','TF-IDF search','Text extraction','Logistic regression','Rule orchestration','Streamlit'],'Proposed Snowflake':['Cortex Analyst','Cortex Search','AI document extraction','Snowpark ML','Cortex Agents','Streamlit in Snowflake']})); n=st.number_input('Annual requests',0,100000000,1000000); mins=st.number_input('Minutes saved per request',0.,120.,3.); rate=st.number_input('Loaded hourly cost ($)',0.,1000.,40.); cost=st.number_input('Annual program costs ($)',0,100000000,150000); st.metric('Illustrative annual net value',f'${n*mins/60*rate-cost:,.0f}'); st.caption('Scenario assumptions only; not validated savings.')
