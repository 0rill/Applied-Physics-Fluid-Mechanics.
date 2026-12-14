"""Compare actual Wokwi serial logs to Python reference (not host C++)."""
from pathlib import Path
import csv, math, re, sys

ROOT = Path(__file__).resolve().parent
ref_path = ROOT / 'data' / 'replay_adc.csv'
log_path = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'wokwi_log.txt'
if not ref_path.exists() or not log_path.exists():
    sys.exit('Missing data/replay_adc.csv or wokwi_log.txt; put this script in the project root.')
with ref_path.open(newline='') as f:
    ref = {int(float(r['t'])):(float(r['alpha_py']),float(r['beta_py'])) for r in csv.DictReader(f)}
num = r'([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?|nan|inf|ovf)'
pattern = re.compile(r'\bt_s:\s*(\d+)\s+h1_m:\s*'+num+r'\s+h2_m:\s*'+num+r'\s+qin_Lmin:\s*'+num+r'\s+alpha:\s*'+num+r'\s+beta:\s*'+num+r'\s+class:\s*(-?\d+)',re.I)
text = log_path.read_text(encoding='utf-8-sig',errors='replace')
# Also accept UTF-16 logs saved by some Windows editors.
if '\x00' in text:
    text = log_path.read_text(encoding='utf-16',errors='replace')
rows = {}
for m in pattern.finditer(text):
    t = int(m[1]); a,b = [float(s) if s.lower()!='ovf' else math.inf for s in (m[5],m[6])]; c=int(m[7]); v=(a,b,c)
    if t in rows and not all(x==y or (math.isnan(x) and math.isnan(y)) for x,y in zip(rows[t],v)):
        sys.exit(f'Conflicting duplicate sample t={t}; use one replay run only.')
    rows[t]=v
if not rows: sys.exit('No complete records found; use original Serial Monitor format (t_s, h1_m, h2_m, qin_Lmin, alpha, beta, class).')
unknown=set(rows)-set(ref)
if unknown: sys.exit(f'Unknown sample indices: {sorted(unknown)}')
valid_ref={t for t,(a,b) in ref.items() if math.isfinite(a) and math.isfinite(b)}
records=[]; errors=[[],[]]; matched=0; mismatch_valid=0
for t,(aw,bw,cw) in sorted(rows.items()):
    a,b=ref[t]; valid=t in valid_ref; valid_w=math.isfinite(aw) and math.isfinite(bw)
    cp=int(a<.8)+2*int(b<.8) if valid else -1
    if valid != valid_w: mismatch_valid+=1
    if valid and valid_w:
        da,db=abs(aw-a),abs(bw-b); errors[0].append(da);errors[1].append(db)
    else: da=db=math.nan
    matched+=int(cw==cp)
    records.append([t,a,aw,da,b,bw,db,cp,cw,int(cw==cp)])
out=ROOT/'data'/'wokwi_comparison.csv'
with out.open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['t_s','alpha_py','alpha_wokwi','abs_error_alpha','beta_py','beta_wokwi','abs_error_beta','class_py','class_wokwi','class_match']);writer.writerows(records)
print(f'Captured samples: {len(rows)}/{len(ref)}')
print(f'Valid reference coverage: {len(set(rows)&valid_ref)}/{len(valid_ref)}')
print(f'Valid numerical pairs: {len(errors[0])}; validity mismatches: {mismatch_valid}')
for name,e in zip(('alpha','beta'),errors):
    if e: print(f'{name}: MAE={sum(e)/len(e):.9g}, RMSE={math.sqrt(sum(x*x for x in e)/len(e)):.9g}, max error={max(e):.9g}')
print(f'Class agreement (including any warm-up records): {matched}/{len(rows)} ({100*matched/len(rows):.4f}%)')
print('Saved:',out)
