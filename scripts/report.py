"""Generate a one-page PDF directly from a genuine Lighthouse JSON report."""
import json, sys
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from xml.sax.saxutils import escape

source = Path(sys.argv[1]); live_url = sys.argv[2]; repo_url = sys.argv[3]
if not source.exists():
    candidates = list(source.parent.glob('*.json'))
    if len(candidates) == 1: source = candidates[0]
    else: raise SystemExit('Lighthouse JSON not found')
r = json.loads(source.read_text(encoding='utf-8'))
if r.get('runtimeError'): raise SystemExit(str(r['runtimeError']))
if r.get('configSettings', {}).get('formFactor') != 'mobile': raise SystemExit('Not a mobile Lighthouse audit')
if r.get('requestedUrl','').rstrip('/') != live_url.rstrip('/'): raise SystemExit('Audit URL does not match the deployed website')
navy = colors.HexColor('#163d4b'); teal = colors.HexColor('#116b69'); gray = colors.HexColor('#465963')
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='Kicker', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=teal, spaceAfter=10))
styles.add(ParagraphStyle(name='MainTitle', fontName='Helvetica-Bold', fontSize=25, leading=29, textColor=navy, spaceAfter=8))
styles.add(ParagraphStyle(name='Sub', fontName='Helvetica', fontSize=11, leading=15, textColor=gray, spaceAfter=15))
styles.add(ParagraphStyle(name='Sect', fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=navy, spaceBefore=16, spaceAfter=8))
styles.add(ParagraphStyle(name='Detail', fontName='Helvetica', fontSize=10, leading=15, textColor=colors.HexColor('#202e36'), spaceAfter=5, splitLongWords=True))
styles.add(ParagraphStyle(name='SmallNote', fontName='Helvetica', fontSize=9, leading=13, textColor=gray, spaceAfter=5))
P=lambda text,style='Detail': Paragraph(text,styles[style])
rows=[['Category','Score','Target','Result']]; passed=True
for key,label,target in [('performance','Performance',80),('accessibility','Accessibility',85),('best-practices','Best Practices',85),('seo','SEO',90)]:
    raw=r['categories'][key]['score']
    if raw is None: raise SystemExit(f'Missing score: {key}')
    score=int(raw*100+0.5); ok=score>=target; passed &= ok
    rows.append([label,str(score),f'{target}+', 'PASS' if ok else 'FAIL'])
fetch_time=datetime.fromisoformat(r['fetchTime'].replace('Z','+00:00')).astimezone(ZoneInfo('Asia/Manila'))
audit_time=fetch_time.strftime('%B %d, %Y, %I:%M %p')+' PHT'
metric=lambda k:escape(str(r['audits'].get(k,{}).get('displayValue','Not reported')))
flow=[P('ACTIVITY 2  /  PERFORMANCE & QUALITY AUDIT','Kicker'),P('Pangasinan Heritage<br/>Digital Showcase','MainTitle'),P('Pangasinan Field Guide','Sub'),P('<b>Student:</b> John Lloyd, Quilas'),P('<b>Framework:</b> Next.js 14.2.35 / Static Site Generation / Atomic Design'),P('Live website and repository','Sect'),P('<b>Website:</b> '+escape(live_url)),P('<b>Repository:</b> '+escape(repo_url)),P('Lighthouse results - mobile','Sect')]
t=Table(rows,colWidths=[220,75,75,130],rowHeights=[27,32,32,32,32])
style=[('BACKGROUND',(0,0),(-1,0),navy),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTNAME',(0,1),(-1,-1),'Helvetica'),('FONTSIZE',(0,0),(-1,-1),10),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),10),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#eef5f4'),colors.white]),('LINEBELOW',(0,-1),(-1,-1),0.6,colors.HexColor('#c6d4d7'))]
for i,row in enumerate(rows[1:],1):
    style.extend([('TEXTCOLOR',(3,i),(3,i),colors.HexColor('#176342' if row[3]=='PASS' else '#a22d2d')),('FONTNAME',(3,i),(3,i),'Helvetica-Bold')])
t.setStyle(TableStyle(style));flow.extend([t,Spacer(1,13),P('<b>Audit time:</b> '+audit_time),P('<b>Tool:</b> Google Lighthouse '+escape(r['lighthouseVersion'])),P('<b>Mode:</b> Mobile navigation, '+escape(str(r['configSettings'].get('throttlingMethod','not reported')))+' throttling'),P('Performance metrics','Sect'),P('<b>First Contentful Paint:</b> '+metric('first-contentful-paint')+' &nbsp;&nbsp; <b>Largest Contentful Paint:</b> '+metric('largest-contentful-paint')),P('<b>Total Blocking Time:</b> '+metric('total-blocking-time')+' &nbsp;&nbsp; <b>Cumulative Layout Shift:</b> '+metric('cumulative-layout-shift')),P('Verification and supporting evidence','Sect'),P('This report was generated from the mobile Lighthouse JSON audit of the deployed website. '+('All four measured categories met the instructor\'s targets.' if passed else 'One or more categories did not meet the required targets. Optimization and a new audit are needed.')),P('The accompanying HTML and JSON files contain the original audit evidence. Scores can vary between runs; automated accessibility checks do not establish full WCAG conformance.','SmallNote')])
out=source.parent/'John_Lloyd_Quilas_Activity_2_Lighthouse_Results.pdf'
SimpleDocTemplate(str(out),pagesize=A4,leftMargin=47,rightMargin=47,topMargin=42,bottomMargin=40,title='Activity 2 Lighthouse Results - John Lloyd, Quilas',author='John Lloyd, Quilas').build(flow)
print(out)
if not passed: sys.exit(2)
