#!/usr/bin/env python3
"""CASE-M203 offline synthetic Microsoft 365 and AI data-protection simulator.
NOT a Microsoft API connector, Purview policy or Copilot emulator.
"""
import argparse,csv,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
LEVEL={'Unlabelled':-1,'Public':0,'Internal':1,'Confidential':2,'Restricted':3}

def rows(name):
    with (ROOT/'data'/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def resources(mode):return {d['document_id']:d for d in rows('documents_'+mode+'.csv')}
def accounts():return {u['user_id']:u for u in rows('users.csv')}
def policy(mode):return json.loads((ROOT/'policies'/f'{mode}.json').read_text())

def access(user,doc,mode):
    p=policy(mode)
    if user['account_type']=='external' and doc['sharing_scope']=='Anyone':allowed=True
    elif doc['sharing_scope']=='Anyone':allowed=True
    elif doc['sharing_scope']=='External':allowed=user['account_type']=='external'
    elif doc['sharing_scope']=='AllStaff':allowed='AllStaff' in user['groups'].split(';')
    elif doc['sharing_scope'].startswith('Group:'):allowed=doc['sharing_scope'][6:] in user['groups'].split(';')
    else:allowed=False
    why=['sharing-scope']
    if allowed and p['require_mfa_on_sensitive'] and LEVEL[doc['classification']]>=2 and user['mfa_enabled']!='true':
        allowed=False;why.append('MFA-required')
    if allowed and p['enforce_classification_sharing'] and LEVEL[doc['classification']]>=2 and user['account_type']=='external':
        allowed=False;why.append('external-sensitive-block')
    return {'decision':'ALLOW' if allowed else 'DENY','reasons':why}

def inventory(mode):
    p=policy(mode);data=resources(mode);findings=[]
    for doc in data.values():
        k=doc['document_id']
        if LEVEL[doc['sensitivity_label']] < LEVEL[doc['classification']]:
            findings.append({'id':'LABEL-'+k,'document_id':k,'severity':'HIGH','issue':'Sensitivity label below classification'})
        if LEVEL[doc['classification']]>=2 and doc['sharing_scope'] in ('Anyone','External','AllStaff'):
            findings.append({'id':'SHARE-'+k,'document_id':k,'severity':'HIGH','issue':'Over-broad sharing for sensitive document'})
    return {'mode':mode,'documents':len(data),'findings':findings,'finding_count':len(findings)}

def dlp(mode):
    p=policy(mode); data=resources(mode);users=accounts();out=[]
    for case in rows('ai_interactions.csv'):
        doc=data[case['document_id']];user=users[case['user_id']]
        can_access=access(user,doc,mode)['decision']=='ALLOW'
        reasons=[]
        if not can_access: reasons.append('No approved document access')
        if p['block_external_ai_sensitive'] and case['ai_channel']=='ExternalAI' and LEVEL[doc['classification']]>=2:reasons.append('External AI + sensitive document')
        if p['block_ai_use_on_unapproved'] and doc['approved_for_ai']!='Y':reasons.append('Document not approved for AI use')
        if p['block_external_ai_sensitive'] and 'STUDENT-FAKE-' in case['prompt_text'] and case['ai_channel']=='ExternalAI':reasons.append('Synthetic personal-data marker')
        decision='BLOCK' if reasons else 'ALLOW'
        out.append({'case_id':case['case_id'],'decision':decision,'expected_hardened':case['expected_hardened'],'reason':'; '.join(reasons) or 'No simulated policy rule triggered'})
    return {'mode':mode,'total':len(out),'blocked':sum(x['decision']=='BLOCK' for x in out),'cases':out}

def audit(mode):
    data=resources(mode);users=accounts();events=[]
    for x in rows('audit_events.csv'):
        doc=data[x['document_id']];actor=users[x['user_id']]
        flags=[]
        if x['event_type'] in ('External_File_Viewed','Anyone_Link_Created') and LEVEL[doc['classification']]>=2:flags.append('Oversharing sensitive information')
        if x['event_type']=='Sensitive_Document_Access' and actor['mfa_enabled']!='true':flags.append('Sensitive access without MFA')
        if x['event_type']=='AI_Prompt_Submitted' and LEVEL[doc['classification']]>=2:flags.append('Sensitive content in AI workflow')
        events.append({'event_id':x['event_id'],'time':x['timestamp_utc'],'document_id':x['document_id'],'flags':flags,'review_priority':'HIGH' if flags else 'LOW'})
    return {'mode':mode,'events':events,'flagged_count':sum(bool(x['flags']) for x in events),'note':'Historical synthetic events remain as recorded; policy changes do not erase past incidents'}

def run_full(mode):
    result={'simulation':'CASE-M203 synthetic offline scenario - no tenant connection','mode':mode,'inventory':inventory(mode),'dlp':dlp(mode),'audit':audit(mode)}
    out=ROOT/'output';out.mkdir(exist_ok=True)
    (out/f'{mode}_report.json').write_text(json.dumps(result,indent=2)+'\n')
    with (out/f'{mode}_dlp_results.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=['case_id','decision','expected_hardened','reason']);w.writeheader();w.writerows(result['dlp']['cases'])
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['inventory','access','dlp','audit','full'])
    ap.add_argument('--mode',choices=['baseline','hardened'],default='baseline')
    ap.add_argument('--user',default='U05');ap.add_argument('--document',default='D02')
    a=ap.parse_args()
    if a.command=='inventory':result=inventory(a.mode)
    elif a.command=='dlp':result=dlp(a.mode)
    elif a.command=='audit':result=audit(a.mode)
    elif a.command=='access':result={'user':a.user,'document':a.document,'mode':a.mode,**access(accounts()[a.user],resources(a.mode)[a.document],a.mode)}
    else:result=run_full(a.mode)
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
