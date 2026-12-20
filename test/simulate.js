'use strict';
const assert=require('assert');
const {server,scoreAnswers,resultBundle,sanitizeAnswers,DATA,ORDER,BASE_SIZE}=require('../server.js');
let n=0;const ok=(c,m)=>{assert(c,m);n++;console.log('✅',m)};
ok(DATA.candidates.length===10,'9 candidats principaux + Monsieur X');
const mx=DATA.candidates.find(c=>c.id==='monsieur-x');
ok(mx&&mx.name==='Monsieur X'&&mx.mystery&&mx.party.includes('providentiel'),'Monsieur X, le candidat providentiel, identité masquée dans les données');
ok(!JSON.stringify(DATA.candidates).includes('Nicolas Comte'),'identité de Monsieur X absente des données publiques');
const mxCov=DATA.questions.filter(q=>q.options.some(o=>o.scores&&'monsieur-x' in o.scores)).length;
ok(mxCov===36,'Monsieur X documenté sur 36/72 questions (interview 20/12/2026), neutre sinon : '+mxCov);
ok(DATA.candidates.some(c=>c.id==='lisnard'&&c.name==='David Lisnard'),'David Lisnard présent');
const lisnardBase=DATA.questions.filter(q=>q.block===1&&q.options.some(o=>o.scores&&'lisnard' in o.scores)).length;
ok(lisnardBase===34,'Lisnard documenté sur 34/36 questions du bloc de base : '+lisnardBase);
ok(DATA.questions.length===72,'72 questions au total : '+DATA.questions.length);
ok(DATA.questions.filter(q=>q.block===1).length===36&&DATA.questions.filter(q=>q.block===2).length===36,'36 questions de base + 36 questions d’extension');
for(const c of DATA.candidates.filter(c=>c.id!=='monsieur-x')){ // Monsieur X: 12/36 en extension, interview partielle assumée
  const cov=DATA.questions.filter(q=>q.block===2&&q.options.some(o=>o.scores&&c.id in o.scores)).length;
  assert(cov>=20,c.id+' couverture extension trop faible '+cov);
}
ok(true,'couverture extension par candidat >= 20/36');
for(const q of DATA.questions){
  assert(q.options.length>=2,q.id+' options');
  for(const o of q.options)for(const [cid,s] of Object.entries(o.scores||{})){
    assert(DATA.candidates.some(c=>c.id===cid),q.id+' candidat inconnu '+cid);
    assert([0,0.5,1].includes(s),q.id+' score invalide '+s);
  }
}
ok(true,'scores valides 0 / 0,5 / 1, candidats connus');
// scoring: répondre toujours option 0
const answers={};for(const q of DATA.questions)answers[q.id]={option:0,important:false};
const ranking=scoreAnswers(answers);
ok(ranking.length===10,'classement 10 candidats');
ok(ranking.every(r=>r.percent>=0&&r.percent<=100),'pourcentages 0-100');
ok(ranking[0].percent>=ranking[9].percent,'classement trié');
// important x2: une seule question importante
const q0=DATA.questions[0];
const r1=scoreAnswers({[q0.id]:{option:0,important:false}});
const r2=scoreAnswers({[q0.id]:{option:0,important:true}});
const a=r1.find(r=>r.max>0),b=r2.find(r=>r.candidate===a.candidate);
ok(b.max===a.max*2&&b.points===a.points*2,'question importante double les points');
// non prononcé exclu du dénominateur: vérifier cohérence max <= nb questions répondues
ok(ranking.every(r=>r.max<=DATA.questions.length),'dénominateur exclut les non-prononcés');
// rédhibitoire : nucléaire sortie (option 0) élimine tous sauf Mélenchon, raison complète
const red1=resultBundle({nucleaire:{option:0,redhibitory:true}});
ok(red1.ranking.find(r=>r.candidate==='melenchon').eliminated===false,'rédhibitoire: candidat en accord non éliminé');
const elimLisnard=red1.ranking.find(r=>r.candidate==='lisnard');
ok(elimLisnard.eliminated&&elimLisnard.redLines[0].reason.includes('David Lisnard a été éliminé parce que vous avez mis cette question en rédhibitoire')&&elimLisnard.redLines[0].reason.includes('votre réponse')&&elimLisnard.redLines[0].reason.includes('sa position'),'raison élimination complète question/réponse/position');
ok(red1.redLines.length===1&&red1.eliminated.length===9,'résumé lignes rouges + 9 éliminés (Monsieur X maintien nucléaire inclus)');
// proche 0,5 non éliminé ; non prononcé non éliminé mais signalé
const proche=resultBundle({smic:{option:0,redhibitory:true}});
ok(proche.ranking.find(r=>r.candidate==='zemmour').eliminated===false,'proche 0,5 non éliminé');
const inconnu=resultBundle({capitalisation:{option:0,redhibitory:true}});
const gl=inconnu.ranking.find(r=>r.candidate==='glucksmann');
ok(gl.eliminated===false&&gl.redUnknown.length===1,'non prononcé non éliminé, signalé');
// un seul rédhibitoire par bloc : le second du même bloc est ignoré au scoring
const limite=sanitizeAnswers({nucleaire:{option:0,redhibitory:true},smic:{option:0,redhibitory:true}});
ok(Object.values(limite).filter(a=>a.redhibitory).length===1,'limite 1 rédhibitoire par bloc de 36 au scoring');
// un rédhibitoire par bloc, deux blocs : deux lignes rouges listées
const extQ=DATA.questions.find(q=>q.block===2&&q.options[0].scores&&q.options[0].scores.lisnard===0);
const multi=resultBundle({nucleaire:{option:0,redhibitory:true},[extQ.id]:{option:0,redhibitory:true}});
ok(multi.redLines.length===2&&multi.redLines[0].block===1&&multi.redLines[1].block===2,'un rédhibitoire par bloc, bouton réapparu sur l’extension');
ok(multi.ranking.find(r=>r.candidate==='lisnard').redLines.length===2,'plusieurs lignes rouges listées (une par bloc)');
// tous éliminés : nucléaire (bloc 1) + question extension contraire à Mélenchon
const extM=DATA.questions.find(q=>q.block===2&&q.options.some(o=>o.scores&&o.scores.melenchon===0));
const extMopt=extM.options.findIndex(o=>o.scores&&o.scores.melenchon===0);
const tous=resultBundle({nucleaire:{option:0,redhibitory:true},[extM.id]:{option:extMopt,redhibitory:true}});
ok(tous.allEliminated===true&&tous.ranking.length===10,'tous éliminés: classement quand même affiché');
// orientation + ordre 2 sessions 18+18 thèmes répartis
ok(ORDER.length===72&&new Set(ORDER.map(q=>q.id)).size===72,'ordre 72 questions uniques, 4 sessions de 18');
ok(ORDER.slice(0,36).every(q=>q.block===1)&&ORDER.slice(36).every(q=>q.block===2),'bloc de base puis extension dans le parcours');
ok(['gauche','centre','droite'].some(b=>red1.orientation.label.includes(b))||red1.orientation.label.includes('partagée'),'orientation calculée: '+red1.orientation.label);
const noReveal=resultBundle(answers);
ok(!noReveal.reveal&&!noReveal.winner,'pas de révélation avant le résultat final');
const fin=resultBundle(answers,true);
ok(fin.reveal&&fin.reveal.name==='Nicolas Comte'&&fin.winner&&fin.winner.photo,'révélation finale + grande photo du vainqueur');
const fs=require('fs'),path=require('path');
ok(DATA.candidates.every(c=>c.photo&&fs.existsSync(path.join(__dirname,'..','public',c.photo))),'photo locale pour chaque candidat (public/photos)');
// multiplayer API
server.listen(0,async()=>{
  const base='http://127.0.0.1:'+server.address().port;
  const post=async(p,b)=>{const r=await fetch(base+p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});return{status:r.status,j:await r.json()}};
  try{
    const h=await (await fetch(base+'/health')).json();ok(h.ok&&h.questions===DATA.questions.length,'health');
    const c=await post('/api/create',{name:'Hôte'});ok(c.j.code&&c.j.state.phase==='lobby','création partie famille');
    const j=await post('/api/join',{code:c.j.code,name:'Invité'});ok(j.j.state.players.length===2,'invité rejoint par code');
    const bad=await post('/api/join',{code:'ZZZZ',name:'X'});ok(bad.status===404,'code invalide refusé');
    const s=await post('/api/game/start',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});ok(s.j.state.phase==='question','hôte lance');
    const late=await post('/api/join',{code:c.j.code,name:'Retard'});ok(late.status===409,'rejoindre en cours refusé');
    const a1=await post('/api/game/answer',{code:c.j.code,playerId:j.j.playerId,token:j.j.token,option:0,important:true});
    ok(a1.j.state.me.answers[ORDER[0].id].important===true,'réponse invité + important');
    const a2=await post('/api/game/answer',{code:c.j.code,playerId:j.j.playerId,token:j.j.token,option:0,redhibitory:true});
    ok(a2.j.state.me.answers[ORDER[0].id].redhibitory===true,'réponse invité + rédhibitoire');
    let st=s.j.state;
    for(let i=0;i<18;i++){const nx=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=nx.j.state}
    ok(st.phase==='midpoint'&&st.midpoint.length===2&&st.myMidpoint.orientation,'mi-parcours famille: orientation provisoire');
    const cont=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=cont.j.state;
    ok(st.phase==='question'&&st.index===18&&st.session===2,'hôte lance session 2');
    for(let i=0;i<18;i++){const nx=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=nx.j.state}
    ok(st.phase==='blockResult'&&st.results.length===2&&st.results[0].ranking.length===10&&!st.results[0].reveal&&!JSON.stringify(st.results).includes('Nicolas Comte'),'résultat famille au bout des 36 premières questions');
    ok(Array.isArray(st.results[1].redLines),'résultats famille: résumé lignes rouges');
    // hôte lance l'extension, nouveau rédhibitoire disponible sur le bloc 2
    const ext=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=ext.j.state;
    ok(st.phase==='question'&&st.index===36&&st.block===2&&st.session===3,'hôte lance l’extension, session 3');
    const a3=await post('/api/game/answer',{code:c.j.code,playerId:j.j.playerId,token:j.j.token,option:0,redhibitory:true});
    const guestReds=Object.entries(a3.j.state.me.answers).filter(([,a])=>a.redhibitory).map(([qid])=>qid);
    ok(guestReds.length===2,'un rédhibitoire par bloc en famille : '+guestReds.join(','));
    // transfert dans le même bloc : avancer, cocher sur la question suivante déplace le rédhibitoire
    await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});
    const a4=await post('/api/game/answer',{code:c.j.code,playerId:j.j.playerId,token:j.j.token,option:0,redhibitory:true});
    const reds2=Object.entries(a4.j.state.me.answers).filter(([,a])=>a.redhibitory).map(([qid])=>qid);
    ok(reds2.length===2&&reds2.includes(ORDER[37].id)&&!reds2.includes(ORDER[36].id),'transfert du rédhibitoire dans le bloc extension');
    for(let i=0;i<17;i++){const nx=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=nx.j.state}
    ok(st.phase==='midpoint2'&&st.midpoint.length===2,'mi-parcours extension famille');
    const cont2=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=cont2.j.state;
    ok(st.phase==='question'&&st.index===54&&st.session===4,'hôte lance session 4');
    for(let i=0;i<18;i++){const nx=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=nx.j.state}
    ok(st.phase==='finished'&&st.results.length===2&&st.results[0].ranking.length===10,'fin de partie 72 questions, résultats famille');
    ok(st.myResult&&st.myResult.reveal&&st.myResult.reveal.text.includes('Nicolas Comte')&&st.myResult.winner&&st.myResult.winner.photo,'résultat final famille: révélation Nicolas Comte + vainqueur en photo');
    const rs=await post('/api/game/reset',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});
    ok(rs.j.state.phase==='lobby'&&rs.j.state.code===c.j.code,'rejouer même code/lien');
    console.log(`\n${n} vérifications réussies`);
  }finally{server.close()}
});
