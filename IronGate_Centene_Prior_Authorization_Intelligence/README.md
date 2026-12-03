# IronGate | Centene Prior Authorization & Utilization Management Intelligence
Independent synthetic demonstration. No real patient information, no affiliation or endorsement implied. Administrative workflow only; never use to deny or determine coverage. Fictional deadlines are not regulatory guidance.

## Run
Python 3.11 or 3.12 recommended. `python -m venv .venv`, then on Windows ` .\.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.\.venv\Scripts\python.exe -m streamlit run app.py`. For Streamlit Community Cloud upload these files to a private GitHub repository and select app.py. No secrets required. Do not upload real data.

## Design and validation
300,000 synthetic requests, sampled from 100,000 member IDs and 2,500 provider IDs; 15 plans, 25 procedure categories, 730 days and 50 fictional policy snippets. Two logistic models use intake features, chronological holdout and 30-day gap; validation.csv contains computed metrics. Synthetic relationships are intentionally simulated. No patient-disjoint validation. Document processing uses labeled text forms, not OCR or PDFs; no separate 150,000-document corpus. Historical completed requests are used for retrospective analysis, not live queues. Plan filtering is not access control. Cortex features are simulated, not connected. Production requires approved policy sources, actual deadline logic, clinical/administrative governance, access controls and validation. Engine smoke tests and syntax checks passed; browser testing not performed.

## Qualification
Snowflake identifies Centene as a payer customer: https://www.snowflake.com/en/solutions/industries/healthcare-and-life-sciences/healthcare-payers/
Centene presented Cortex AI and Streamlit at Snowflake Summit Encore 2025: https://www.snowflake.com/webinars/snowflake-summit-encore-healthcare-payers-20250805/
