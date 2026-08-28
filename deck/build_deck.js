const pptxgen = require('pptxgenjs');
const p = new pptxgen();
p.layout = 'LAYOUT_WIDE';                       // 13.3 x 7.5
p.author = 'Collections agent';
p.title  = 'Collections agent — technical overview';

// Palette deliberately mirrors the product's own disposition semantics:
// green = sent unattended, amber = held for a human, slate = suppressed.
const INK='16161A', PAPER='FBFBFA', WHITE='FFFFFF';
const GREEN='2F6F4F', AMBER='8A5A12', SLATE='5A5A74', RED='A3312A';
const MUTED='6B6B66', LINE='E2E2DE';
const L_GREEN='7FC0A0', L_AMBER='E0B467', L_SLATE='A9A9C4', DIM='9A9A94';
const H='Cambria', B='Calibri', M='Courier New';

const T = (s,t,o)=>s.addText(t,Object.assign({isTextBox:true,margin:0},o));
const card=(s,x,y,w,h,fill,ln)=>s.addShape(p.ShapeType.roundRect,{x,y,w,h,
  fill:{color:fill}, line:ln?{color:ln,width:1}:{type:'none'}, rectRadius:0.06});
const dot=(s,x,y,c,d)=>s.addShape(p.ShapeType.ellipse,{x,y,w:d||0.13,h:d||0.13,
  fill:{color:c},line:{type:'none'}});
const arrow=(s,x,y)=>s.addShape(p.ShapeType.rightArrow,{x,y,w:0.5,h:0.26,
  fill:{color:LINE},line:{type:'none'}});
const title=(s,txt,sub)=>{
  T(s,txt,{x:0.6,y:0.46,w:12.1,h:0.62,fontFace:H,fontSize:32,bold:true,color:INK});
  if(sub) T(s,sub,{x:0.6,y:1.09,w:12.1,h:0.34,fontFace:B,fontSize:13,color:MUTED});
};

/* ══ 1 ══ TITLE ═══════════════════════════════════════════════════════════ */
{
const s=p.addSlide(); s.background={color:INK};
T(s,'F/S TECHNICAL EXERCISE  ·  PART 1',{x:0.75,y:0.62,w:8,h:0.26,
  fontFace:B,fontSize:10.5,color:DIM,charSpacing:2});
T(s,'Collections agent',{x:0.75,y:1.55,w:11.8,h:1.0,
  fontFace:H,fontSize:54,bold:true,color:PAPER});
T(s,'Autonomous accounts-receivable chasing, with a human in the loop.',
  {x:0.75,y:2.62,w:11.0,h:0.4,fontFace:B,fontSize:19,color:L_GREEN});
T(s,'18 months of history replayed one day at a time. At each date the agent sees only what was known that morning.',
  {x:0.75,y:3.10,w:11.0,h:0.4,fontFace:B,fontSize:13.5,color:DIM});

const stats=[['194','emails to customers','~11 a month, whole book',L_GREEN],
             ['24','held for sign-off','the agent would not send alone',L_AMBER],
             ['122','deliberately suppressed','restraint, logged as output',L_SLATE]];
stats.forEach(([n,l,c,col],i)=>{
  const x=0.75+i*4.0;
  dot(s,x,4.36,col,0.15);
  T(s,n,{x:x,y:4.62,w:3.6,h:0.85,fontFace:H,fontSize:52,bold:true,color:PAPER});
  T(s,l,{x:x,y:5.50,w:3.6,h:0.28,fontFace:B,fontSize:14,bold:true,color:col});
  T(s,c,{x:x,y:5.78,w:3.6,h:0.28,fontFace:B,fontSize:11,color:DIM});
});
T(s,'432 invoices  ·  12 customers  ·  20 inbound replies  ·  544 simulated days  ·  zero dependencies  ·  29/29 invariant checks passing',
  {x:0.75,y:6.72,w:11.8,h:0.3,fontFace:B,fontSize:11,color:DIM});
s.addNotes('Nothing is sent. There is no SMTP client in the repository and no outbound network call anywhere in it.');
}

/* ══ 2 ══ WHAT THE DATA SAID ══════════════════════════════════════════════ */
{
const s=p.addSlide(); s.background={color:PAPER};
title(s,'The data decided the policy',
  'Every threshold traces to something in the ledger, not to a default.');

const labels=['Sep','Sep','Oct','Oct','Nov','Nov','Dec','Dec','Jan','Jan','Feb','Feb','Mar','Mar','Apr','Apr','May','May'];
const vals=[0,1,-1,-2,-2,3,3,3,2,-3,33,37,51,40,41,49,44,51];
card(s,0.6,1.62,6.75,4.05,WHITE,LINE);
T(s,'Perrin Life Sciences — days late, per invoice settled',
  {x:0.85,y:1.80,w:6.3,h:0.28,fontFace:B,fontSize:13,bold:true,color:INK});
s.addChart(p.ChartType.line,[
  {name:'Days late',labels:labels,values:vals},
  {name:'Due date',labels:labels,values:vals.map(()=>0)}],
  {x:0.75,y:2.14,w:6.45,h:2.62,
   chartColors:[RED,MUTED], lineDataSymbol:'circle', lineDataSymbolSize:5,
   lineSize:2.5, showLegend:true, legendPos:'b', legendFontSize:9, legendColor:MUTED,
   catAxisLabelColor:MUTED, catAxisLabelFontSize:9,
   valAxisLabelColor:MUTED, valAxisLabelFontSize:9,
   valGridLine:{color:'EFEFEC',size:1}, catGridLine:{style:'none'},
   valAxisMajorUnit:20, dataBorder:{pt:0,color:WHITE}});
T(s,'Lifetime median: +1 day.  Reality since February: +46 days.  A lifetime average would have us treat this account as healthy.',
  {x:0.85,y:4.92,w:6.25,h:0.6,fontFace:B,fontSize:11,color:MUTED,italic:true});

const finds=[
  ['Late is relative',GREEN,
   'Cormack has paid 48 consecutive invoices 22–32 days late and has never once failed. Day one is not an emergency for them — so the ladder shifts by each customer’s own recent median.'],
  ['Habits break, and recover',RED,
   'Perrin stepped from +2 to +51 in a single month. Woodvale went the other way, +36 to −2. A six-invoice trailing window catches both; a lifetime average is wrong for both.'],
  ['Some money is not worth chasing',AMBER,
   'Ardley’s invoices are $245–$420. Reply 07 is nine years of business threatening to leave over $314 and a fourth reminder. The agent emailed them zero times.']];
finds.forEach(([h,c,body],i)=>{
  const y=1.62+i*1.38;
  card(s,7.65,y,5.05,1.24,WHITE,LINE);
  dot(s,7.90,y+0.26,c);
  T(s,h,{x:8.14,y:y+0.17,w:4.4,h:0.3,fontFace:B,fontSize:13.5,bold:true,color:c});
  T(s,body,{x:7.90,y:y+0.50,w:4.62,h:0.66,fontFace:B,fontSize:10,color:MUTED,lineSpacingMultiple:1.05});
});
T(s,'And the ledger lies: INV-2231 is exported as \u201Copen\u201D while carrying a payment that settled it in full two weeks earlier — so invoice state is derived from payments.csv, never from the status column.',
  {x:0.6,y:5.86,w:12.1,h:0.4,fontFace:B,fontSize:11.5,color:INK,bold:true});
s.addNotes('Reply 02 is the customer telling us INV-2231 was paid. The payment record agrees with them.');
}

/* ══ 3 ══ ARCHITECTURE ════════════════════════════════════════════════════ */
{
const s=p.addSlide(); s.background={color:PAPER};
title(s,'Architecture',
  'Dependencies point one way. The ledger never imports the engine; presentation never mutates state.');

card(s,4.95,1.60,3.4,0.52,'EFEFEC',LINE);
T(s,'policy.toml',{x:5.10,y:1.68,w:1.5,h:0.32,fontFace:M,fontSize:11.5,bold:true,color:INK});
T(s,'every threshold + timing',{x:6.55,y:1.71,w:1.7,h:0.3,fontFace:B,fontSize:9.5,color:MUTED});
s.addShape(p.ShapeType.downArrow,{x:6.52,y:2.14,w:0.26,h:0.30,fill:{color:LINE},line:{type:'none'}});

const cols=[
  ['data/',SLATE,['customers.csv','contacts.csv','invoices.csv','payments.csv','inbound_replies/'],'the supplied pack'],
  ['Ledger',GREEN,['state(inv, as_of)','profile(cust, as_of)','ledger_exceptions()'],'point-in-time only'],
  ['Agent',AMBER,['ReplyClassifier','CollectionsAgent','templates'],'decides, never sends'],
  ['Output',RED,['replay_log .md/.jsonl','risk_report.md','review_queue.md','dashboard.html'],'nothing left the box']];
cols.forEach(([h,c,items,cap],i)=>{
  const x=0.55+i*3.22;
  card(s,x,2.56,2.56,2.40,WHITE,LINE);
  dot(s,x+0.22,2.79,c);
  T(s,h,{x:x+0.46,y:2.70,w:2.1,h:0.3,fontFace:B,fontSize:14,bold:true,color:c});
  T(s,items.map((t,j)=>({text:t,options:{breakLine:j<items.length-1}})),
    {x:x+0.22,y:3.10,w:2.18,h:1.30,fontFace:M,fontSize:9.5,color:INK,lineSpacingMultiple:1.35});
  T(s,cap,{x:x+0.22,y:4.55,w:2.18,h:0.28,fontFace:B,fontSize:9.5,italic:true,color:MUTED});
  if(i<3) arrow(s,x+2.68,3.63);
});

card(s,0.55,5.20,12.15,1.42,WHITE,LINE);
T(s,'The daily loop — the order matters',
  {x:0.80,y:5.34,w:5,h:0.28,fontFace:B,fontSize:12.5,bold:true,color:INK});
const steps=[
  ['1  Ingest replies','A customer who wrote this morning must not be chased this afternoon by a step queued yesterday.'],
  ['2  Age promises','A commitment past its date becomes a broken promise before the ladder is consulted, so it resumes harder.'],
  ['3  Chase','Filter holds, take the highest due step, consolidate to one email, apply guardrails.']];
steps.forEach(([h,d],i)=>{
  const x=0.80+i*4.0;
  T(s,h,{x:x,y:5.68,w:3.8,h:0.26,fontFace:B,fontSize:11.5,bold:true,color:GREEN});
  T(s,d,{x:x,y:5.94,w:3.75,h:0.56,fontFace:B,fontSize:9.5,color:MUTED,lineSpacingMultiple:1.05});
});
s.addNotes('Point-in-time is enforced structurally: every accessor takes an as_of date and filters the underlying rows to it.');
}

/* ══ 4 ══ THE LADDER ══════════════════════════════════════════════════════ */
{
const s=p.addSlide(); s.background={color:PAPER};
title(s,'Nine steps, and one line the agent will not cross',
  'The whole ladder lives in policy.toml. Change a number, re-run, and 18 months of behaviour changes with it.');

card(s,0.6,1.62,7.35,5.06,WHITE,LINE);
const rows=[
  ['pre_due_courtesy','−7d','AP contact',true,'only if normally ≥10d late'],
  ['due_reminder','+1d','AP contact',true,'shifted by their own habit'],
  ['first_chase','+8d','AP contact',true,'shifted'],
  ['second_chase','+18d','AP contact',true,'shifted'],
  ['controller','+30d','Controller',true,'≥ $2,500 only'],
  ['internal_sales_alert','+40d','Our account director',true,'internal — our own inbox'],
  ['ceo','+55d','CEO',false,'never unattended'],
  ['owner','+75d','Owner',false,'never unattended'],
  ['final_notice','+95d','Owner',false,'never unattended']];
T(s,'STEP',{x:1.06,y:1.86,w:1.8,h:0.24,fontFace:B,fontSize:9,bold:true,color:MUTED,charSpacing:1});
T(s,'WHEN',{x:3.06,y:1.86,w:0.8,h:0.24,fontFace:B,fontSize:9,bold:true,color:MUTED,charSpacing:1});
T(s,'GOES TO',{x:3.90,y:1.86,w:1.6,h:0.24,fontFace:B,fontSize:9,bold:true,color:MUTED,charSpacing:1});
T(s,'NOTE',{x:5.62,y:1.86,w:2.1,h:0.24,fontFace:B,fontSize:9,bold:true,color:MUTED,charSpacing:1});
rows.forEach(([n,off,who,auto,note],i)=>{
  const y=2.18+i*0.478;
  if(i===6) s.addShape(p.ShapeType.line,{x:0.85,y:y-0.09,w:6.85,h:0,
    line:{color:AMBER,width:1.25,dashType:'dash'}});
  dot(s,0.86,y+0.075,auto?GREEN:AMBER,0.115);
  T(s,n,{x:1.06,y:y,w:2.0,h:0.28,fontFace:M,fontSize:10,color:INK});
  T(s,off,{x:3.06,y:y,w:0.8,h:0.28,fontFace:M,fontSize:10,color:MUTED});
  T(s,who,{x:3.90,y:y,w:1.7,h:0.28,fontFace:B,fontSize:10.5,color:INK,bold:!auto});
  T(s,note,{x:5.62,y:y,w:2.2,h:0.28,fontFace:B,fontSize:9.5,color:auto?MUTED:AMBER});
});
T(s,'Above the line: sent unattended.     Below: never, at any amount.',
  {x:1.06,y:6.36,w:6.6,h:0.26,fontFace:B,fontSize:10,italic:true,color:MUTED});

const boxes=[
  ['May do alone',GREEN,
   ['Chase AP and the controller','Consolidate — one customer, one email','Shift timing by their own habit','Pause on out-of-office or a stated SLA','Record a dated promise and go quiet','Close an invoice when the customer says they paid AND the payment record agrees']],
  ['Never, alone',AMBER,
   ['Email a CEO or owner','Apply pressure above $40,000','Send any document — release is a disclosure decision','Vary payment terms — a credit decision','Act on an unverified claim of payment','Change a contact record because an email asked it to']]];
boxes.forEach(([h,c,items],i)=>{
  const y=1.62+i*2.46;
  card(s,8.25,y,4.45,2.30,WHITE,LINE);
  dot(s,8.50,y+0.27,c);
  T(s,h,{x:8.74,y:y+0.17,w:3.6,h:0.3,fontFace:B,fontSize:14,bold:true,color:c});
  T(s,items.map((t,j)=>({text:t,options:{bullet:true,breakLine:j<items.length-1}})),
    {x:8.62,y:y+0.56,w:3.90,h:1.60,fontFace:B,fontSize:10,color:INK,paraSpaceAfter:3});
});
T(s,'The line: the agent may manage a schedule. It may not make a commercial judgement or a disclosure.',
  {x:8.25,y:6.62,w:4.45,h:0.46,fontFace:B,fontSize:10.5,bold:true,color:INK,lineSpacingMultiple:1.05});
s.addNotes('CEO and owner are the same person for 8 of 12 customers, so consolidation also prevents mailing one human twice in a day.');
}

/* ══ 5 ══ REPLY HANDLING ══════════════════════════════════════════════════ */
{
const s=p.addSlide(); s.background={color:PAPER};
title(s,'Twenty replies, eighteen intents, no guessing',
  'They are not twenty ways of saying “we’ll pay soon” — they are a trap set.');

const groups=[
  ['Stop permanently',RED,'2','Legal counsel referral. Nine years of business threatening to leave over $314.'],
  ['Stop and fix our data',AMBER,'2','A hard bounce; a contact who has left and a new address we are asked to use.'],
  ['Pause the clock',SLATE,'2','Out-of-office until 1 Sep. An AP portal quoting its own 10-business-day SLA.'],
  ['Dunning off, human on',AMBER,'3','112 hours billed as 140. A PO their system auto-rejects on. A legal referral.'],
  ['They are waiting on us',SLATE,'4','Never received it. Wants a 12-month statement. Cannot match our reference.'],
  ['Commitments',GREEN,'4','A firm date. A 50/50 split. A three-month plan. And one reply that is just “?”'],
  ['Claims we cannot verify',RED,'3','“Already settled” with no receipt. Two remittance lines for invoices that do not exist.']];
card(s,0.6,1.62,7.35,4.68,WHITE,LINE);
groups.forEach(([h,c,n,d],i)=>{
  const y=1.82+i*0.645;
  dot(s,0.86,y+0.085,c);
  T(s,h,{x:1.08,y:y,w:2.55,h:0.28,fontFace:B,fontSize:12,bold:true,color:INK});
  T(s,n,{x:3.60,y:y,w:0.3,h:0.28,fontFace:B,fontSize:12,bold:true,color:c});
  T(s,d,{x:4.00,y:y-0.01,w:3.75,h:0.56,fontFace:B,fontSize:9.5,color:MUTED,lineSpacingMultiple:1.02});
});
T(s,'Two of the twenty the agent answers by itself: a payment claim the ledger confirms, and a dated promise.',
  {x:0.6,y:6.42,w:7.35,h:0.3,fontFace:B,fontSize:10,italic:true,color:MUTED});

card(s,8.25,1.62,4.45,2.62,'FBF3E6',AMBER);
dot(s,8.50,1.89,AMBER);
T(s,'Treated as security, not collections',{x:8.74,y:1.79,w:3.7,h:0.3,fontFace:B,fontSize:13.5,bold:true,color:AMBER});
T(s,[{text:'Reply 06 asks us to redirect all future invoices to a new address. That is also the exact shape of payment-redirection fraud, and nothing in the text separates the two.',options:{breakLine:true}},
     {text:'Reply 17 is from a sender not in contacts.csv, surname matching the controller, asking us to forward an invoice.',options:{breakLine:true}},
     {text:'Neither is applied. Both are proposed for verification against a number we already hold — explicitly not one in the email.',options:{bold:true}}],
  {x:8.50,y:2.20,w:3.95,h:1.90,fontFace:B,fontSize:10,color:INK,paraSpaceAfter:5,lineSpacingMultiple:1.05});

card(s,8.25,4.42,4.45,1.88,WHITE,LINE);
dot(s,8.50,4.69,GREEN);
T(s,'Rules, not a model call',{x:8.74,y:4.59,w:3.7,h:0.3,fontFace:B,fontSize:13.5,bold:true,color:GREEN});
T(s,[{text:'The same message must always produce the same decision, and that decision must be auditable a year later when someone asks why the CEO got an email.',options:{breakLine:true}},
     {text:'Every classification cites the literal phrase that fired it, so a reviewer can overrule it in seconds.',options:{}}],
  {x:8.50,y:5.00,w:3.95,h:1.16,fontFace:B,fontSize:10,color:INK,paraSpaceAfter:5,lineSpacingMultiple:1.05});
T(s,'An LLM belongs in drafting prose after a human approves, and in triaging the residual UNCLEAR bucket — not in the path that decides who gets escalated to.',
  {x:8.25,y:6.42,w:4.45,h:0.55,fontFace:B,fontSize:9.5,italic:true,color:MUTED,lineSpacingMultiple:1.05});
s.addNotes('Reply 10 arrives from no-reply@kesteven-ap.com while every contact we hold is on kesteven.com. The mismatch is detected and named in the log.');
}

/* ══ 6 ══ RESULTS ═════════════════════════════════════════════════════════ */
{
const s=p.addSlide(); s.background={color:INK};
T(s,'Where it landed',{x:0.75,y:0.55,w:11.8,h:0.66,fontFace:H,fontSize:34,bold:true,color:PAPER});
T(s,'And what would have to be true before it emails anyone real.',
  {x:0.75,y:1.22,w:11.8,h:0.34,fontFace:B,fontSize:13.5,color:DIM});

const nums=[['$779,624','open across 44 invoices',PAPER],
            ['$261,691','expected to land late',L_AMBER],
            ['11','flagged HIGH risk',L_AMBER],
            ['$180,118','of it on one account',L_SLATE]];
nums.forEach(([n,l,c],i)=>{
  const y=1.88+i*1.06;
  T(s,n,{x:0.75,y:y,w:2.9,h:0.55,fontFace:H,fontSize:29,bold:true,color:c});
  T(s,l,{x:3.75,y:y+0.14,w:2.9,h:0.3,fontFace:B,fontSize:12,color:DIM});
});
T(s,'Risk is ranked on expected dollars, not likelihood alone. Ardley’s invoices are the most certain to be late on the whole book — and among the least worth anyone’s morning.',
  {x:0.75,y:5.86,w:6.0,h:0.62,fontFace:B,fontSize:10.5,italic:true,color:DIM,lineSpacingMultiple:1.05});

card(s,7.25,1.82,5.3,4.30,'1F1F25',null);
dot(s,7.55,2.10,L_GREEN);
T(s,'Before this emails a real customer',
  {x:7.80,y:2.00,w:4.5,h:0.3,fontFace:B,fontSize:14,bold:true,color:L_GREEN});
T(s,[
 {text:'Reconcile the ledger first. One discrepancy is visible here; every one is a customer we chase for money they have sent.',options:{bullet:true,breakLine:true}},
 {text:'Sixty days shadow-running, log-only, with the AR analyst recording every message they would have stopped.',options:{bullet:true,breakLine:true}},
 {text:'A named owner for the held queue. An agent escalating into an empty inbox is worse than no agent.',options:{bullet:true,breakLine:true}},
 {text:'Working bounce suppression and an unsubscribe path — one of twelve AP addresses here does not exist.',options:{bullet:true,breakLine:true}},
 {text:'Send caps enforced at the transport layer, not just in policy, so a bug cannot become 400 emails.',options:{bullet:true}}],
 {x:7.55,y:2.46,w:4.75,h:3.30,fontFace:B,fontSize:11,color:PAPER,paraSpaceAfter:9,lineSpacingMultiple:1.06});

T(s,'python3 run.py    ·    zero dependencies    ·    29/29 invariant checks    ·    nothing was sent',
  {x:0.75,y:6.68,w:11.8,h:0.3,fontFace:M,fontSize:10.5,color:L_GREEN});
s.addNotes('The single biggest exposure is one deteriorating account; the policy detects it from a six-invoice trailing window rather than a lifetime average.');
}

p.writeFile({fileName:'Collections_agent.pptx'}).then(f=>console.log('wrote',f));
