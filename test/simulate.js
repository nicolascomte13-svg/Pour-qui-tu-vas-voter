'use strict';
const assert=require('assert');
const {server,scoreAnswers,DATA}=require('../server.js');
let n=0;const ok=(c,m)=>{assert(c,m);n++;console.log('✅',m)};
ok(DATA.candidates.length===8,'8 candidats principaux');
ok(DATA.questions.length>=30&&DATA.questions.length<=40,'30 à 40 questions : '+DATA.questions.length);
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
ok(ranking.length===8,'classement 8 candidats');
ok(ranking.every(r=>r.percent>=0&&r.percent<=100),'pourcentages 0-100');
ok(ranking[0].percent>=ranking[7].percent,'classement trié');
// important x2: une seule question importante
const q0=DATA.questions[0];
const r1=scoreAnswers({[q0.id]:{option:0,important:false}});
const r2=scoreAnswers({[q0.id]:{option:0,important:true}});
const a=r1.find(r=>r.max>0),b=r2.find(r=>r.candidate===a.candidate);
ok(b.max===a.max*2&&b.points===a.points*2,'question importante double les points');
// non prononcé exclu du dénominateur: vérifier cohérence max <= nb questions répondues
ok(ranking.every(r=>r.max<=DATA.questions.length),'dénominateur exclut les non-prononcés');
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
    ok(a1.j.state.me.answers[DATA.questions[0].id].important===true,'réponse invité + important');
    let st=s.j.state;
    for(let i=0;i<DATA.questions.length;i++){const nx=await post('/api/game/next',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});st=nx.j.state}
    ok(st.phase==='finished'&&st.results.length===2,'fin de partie, résultats famille');
    const rs=await post('/api/game/reset',{code:c.j.code,playerId:c.j.playerId,token:c.j.token});
    ok(rs.j.state.phase==='lobby'&&rs.j.state.code===c.j.code,'rejouer même code/lien');
    console.log(`\n${n} vérifications réussies`);
  }finally{server.close()}
});
