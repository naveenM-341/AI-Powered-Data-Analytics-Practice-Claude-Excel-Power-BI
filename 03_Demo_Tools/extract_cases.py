"""Run: python extract_cases.py /path/to/01_Messy_Source_PDFs output.csv
Install dependency: pip install pypdf
Reads source PDFs only, never the instructor answer key.
"""
import csv,re,sys
from pathlib import Path
from datetime import datetime
from pypdf import PdfReader
LABELS={'Matter reference':'Matter_ID','Case no':'Case_Number','Dispute category':'Case_Type','Forum':'Forum','City':'City','State':'State','Claimant':'Claimant','Respondent':'Respondent','Client':'Client_Name','Client role':'Client_Role','Lead counsel':'Lead_Advocate','Agreement date':'Contract_Date','Filed on':'Filing_Date','Last hearing':'Last_Hearing','Next listing':'Next_Hearing','Response due':'Response_Deadline','Principal claimed':'Claim_INR','Payments received':'Paid_INR','Balance outstanding':'Outstanding_INR','Legal fee budget':'Legal_Fee_INR','Current status':'Status','Review priority':'Priority','Invoice ref':'Invoice_Reference','Contract reference':'Contract_Reference','Contact email':'Client_Email','Contact telephone':'Client_Phone','Missing document':'Document_Missing','Settlement offer':'Settlement_Offer_INR','Next action':'Next_Action'}
FIELDS=list(LABELS.values())+['Source_File']
DATES={'Contract_Date','Filing_Date','Last_Hearing','Next_Hearing','Response_Deadline'}
UPPER={'Matter_ID','Case_Number','Invoice_Reference','Contract_Reference'}
def extract(path):
 out={};raw={}
 for page_no,page in enumerate(PdfReader(path).pages,1):
  for line in page.extract_text().splitlines():
   if ':' not in line:continue
   label,value=line.split(':',1);key=next((v for k,v in LABELS.items() if k.lower()==' '.join(label.lower().split())),None)
   if not key:continue
   value=' '.join(value.split());raw[key]={'page':page_no,'raw_value':value}
   if key in DATES:
    for fmt in ['%d/%m/%Y','%d-%m-%Y','%d.%m.%Y','%d %b %Y','%d %B %Y']:
     try:value=datetime.strptime(value,fmt).date().isoformat();break
     except ValueError:pass
    else:raise ValueError(f'Unparseable date {path} {key}')
   elif key.endswith('_INR'):value=int(float(re.sub(r'[^0-9.]','',value.replace('Rs.',''))))
   elif key in UPPER:value=value.upper()
   elif key=='Client_Email':value=value.lower()
   elif key!='Client_Phone':value=value.title()
   out[key]=value
 out['Source_File']=path.name
 missing=set(FIELDS)-out.keys()
 if missing:raise ValueError(f'{path}: missing fields {missing}')
 assert out['Claim_INR']-out['Paid_INR']==out['Outstanding_INR']
 return out,raw
if __name__=='__main__':
 import json
 folder=Path(sys.argv[1]);target=Path(sys.argv[2]);rows=[];evidence={}
 for path in sorted(folder.glob('*.pdf')):
  row,ev=extract(path);rows.append(row);evidence[path.name]=ev
 if not rows:raise ValueError('No PDF files found')
 assert len({r['Matter_ID'] for r in rows})==len(rows),'Duplicate matter IDs'
 with target.open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,FIELDS);w.writeheader();w.writerows(rows)
 target.with_suffix('.evidence.json').write_text(json.dumps(evidence,indent=2))
 print(f'Extracted {len(rows)} cases to {target}; evidence includes source page and raw value.')
