'use strict';
const http=require('http'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const PORT=process.env.PORT||3000;
const DATA=JSON.parse(fs.readFileSync(path.join(__dirname,'data.json'),'utf8'));
const games=new Map();
// Parcours : bloc de base 36 questions (2 sessions de 18), puis extension
// facultative de 36 questions (2 sessions de 18), total 72. Dans chaque bloc,
// questions paires puis impaires pour répartir les thèmes entre les sessions.
const BASE_SIZE=36, EXTENSION_SIZE=36, SESSION_SIZE=18;
const blockOf=q=>q.block||(DATA.questions.indexOf(q)<BASE_SIZE?1:2);
const interleave=list=>[...list.filter((_,i)=>i%2===0),...list.filter((_,i)=>i%2===1)];
const ORDER=[...interleave(DATA.questions.slice(0,BASE_SIZE)),...interleave(DATA.questions.slice(BASE_SIZE,BASE_SIZE+EXTENSION_SIZE))];
const sessionOfIndex=i=>Math.floor(i/SESSION_SIZE)+1; // 1..4
// Un seul rédhibitoire par bloc de 36 : on ne garde que le premier rencontré
// dans l'ordre du parcours (l'interface et le serveur famille transfèrent le
// choix avant d'en arriver là).
function sanitizeAnswers(answers){
  const out={},redUsed={1:false,2:false};
  for(const q of ORDER){
    const a=answers&&answers[q.id]; if(!a)continue;
    const copy={...a};
    if(copy.redhibitory||copy.red){
      const b=blockOf(q);
      if(redUsed[b]){copy.redhibitory=false;delete copy.red}
      else{copy.redhibitory=true;redUsed[b]=true}
    }
    if(copy.redhibitory)copy.important=false; // choix exclusif : Normal / Très important / Rédhibitoire
    out[q.id]=copy;
  }
  return out;
}
const BLOCS={melenchon:'gauche',roussel:'gauche',glucksmann:'gauche',philippe:'centre',attal:'centre',retailleau:'droite',lisnard:'droite',lepen:'droite',zemmour:'droite','monsieur-x':'centre'};
// Monsieur X : identité masquée avant le résultat des 36 premières questions
// (jamais dans /api/data ni à l'orientation de mi-parcours, session 1).
// Révélation dès l'interruption/résultat des 36 (2 sessions de 18), puis choix
// de terminer ou de continuer l'extension de 36 pour affiner ; rappel au final 72.
const REVEAL={candidate:'monsieur-x',name:'Nicolas Comte',photo:'photos/monsieur-x.jpg',
 text:'Le candidat providentiel, c’est Nicolas Comte !',
 budget:'Programme chiffré mesure par mesure (interview du 20/12/2026) : solde estimé ~-2,9 Md€ par an, quasiment équilibré. Signature : modernisation grâce aux évolutions technologiques (IA à l’école, outils d’aide aux médecins, simplification administrative, systèmes défensifs modernes, voiture électrique), 36 heures, ISF, immigration de travail et naturalisation des cotisants.'};
const id=()=>crypto.randomBytes(8).toString('hex');
const code4=()=>{let c;do{c=Array.from({length:4},()=>'ABCDEFGHJKLMNPQRSTUVWXYZ'[Math.floor(Math.random()*24)]).join('')}while(games.has(c));return c};
function json(res,code,obj){res.writeHead(code,{'Content-Type':'application/json; charset=utf-8'});res.end(JSON.stringify(obj))}
function body(req){return new Promise(r=>{let d='';req.on('data',c=>d+=c);req.on('end',()=>{try{r(JSON.parse(d||'{}'))}catch{r({})}})})}
function cleanName(n){return String(n||'Joueur').trim().slice(0,24)||'Joueur'}
// Scoring: 1 exact, 0.5 proche, 0 contraire, absent = non prononcé (exclu du dénominateur)
// Rédhibitoire : score 0 net sur une question marquée 🚫 = candidat éliminé (0,5 proche non éliminé,
// non prononcé non éliminé mais signalé). Très important = points doublés. Choix exclusif : Normal / Très important / Rédhibitoire.
function scoreAnswers(rawAnswers){ // answers: {questionId:{option,important,redhibitory}}
  const answers=sanitizeAnswers(rawAnswers);
  const out={};
  for(const cand of DATA.candidates){
    let pts=0,max=0,details=[],redLines=[],redUnknown=[];
    for(const q of DATA.questions){
      const a=answers[q.id]; if(!a) continue;
      const opt=q.options[a.option]; if(!opt) continue;
      const sc=opt.scores?opt.scores[cand.id]:null;
      const w=a.important?2:1, red=!!(a.redhibitory||a.red);
      const position=(q.positions&&q.positions[cand.id])||'Position publique non retrouvée';
      if(sc===null||sc===undefined){
        details.push({qid:q.id,theme:q.theme,question:q.question,choice:opt.label,budgetNote:opt.budgetNote||null,status:'non prononcé',points:null,position,redhibitory:red});
        if(red)redUnknown.push({qid:q.id,theme:q.theme,question:q.question,choice:opt.label,position});
        continue}
      pts+=sc*w; max+=w;
      details.push({qid:q.id,theme:q.theme,question:q.question,choice:opt.label,budgetNote:opt.budgetNote||null,status:sc===1?'accord':sc===0.5?'proche':'désaccord',points:sc*w,position,redhibitory:red});
      if(red&&sc===0)redLines.push({qid:q.id,theme:q.theme,question:q.question,choice:opt.label,position,
        reason:`${cand.name} a été éliminé parce que vous avez mis cette question en rédhibitoire : « ${q.question} », votre réponse : « ${opt.label} », sa position : ${position}`});
    }
    out[cand.id]={candidate:cand.id,name:cand.name,party:cand.party,photo:cand.photo||null,mystery:!!cand.mystery,budget:cand.budget||null,budgetSheet:cand.budgetSheet||null,bloc:BLOCS[cand.id]||'centre',
      points:Math.round(pts*10)/10,max,percent:max?Math.round(1000*pts/max)/10:0,
      eliminated:redLines.length>0,redLines,redUnknown,details};
  }
  return Object.values(out).sort((a,b)=>(a.eliminated-b.eliminated)||b.percent-a.percent||b.points-a.points);
}
function orientation(ranking){
  const pool=ranking.filter(r=>!r.eliminated).length?ranking.filter(r=>!r.eliminated):ranking;
  const avg={};for(const b of ['gauche','centre','droite']){const l=pool.filter(r=>r.bloc===b);avg[b]=l.length?Math.round(10*l.reduce((t,r)=>t+r.percent,0)/l.length)/10:0}
  const sorted=Object.entries(avg).sort((a,b)=>b[1]-a[1]);
  const label=sorted[0][1]-sorted[1][1]<5?'plutôt partagée / au centre':('plutôt à '+(sorted[0][0]==='centre'?'au centre':sorted[0][0]==='gauche'?'gauche':'droite'));
  return {label,averages:avg};
}
function redSummary(rawAnswers){
  const answers=sanitizeAnswers(rawAnswers);
  return ORDER.filter(q=>answers[q.id]&&answers[q.id].redhibitory)
    .map(q=>({qid:q.id,block:blockOf(q),theme:q.theme,question:q.question,choice:q.options[answers[q.id].option].label}));
}
function resultBundle(answers,revealNow){
  const ranking=scoreAnswers(answers);
  const winner=ranking.find(r=>!r.eliminated)||ranking[0];
  const out={ranking,orientation:orientation(ranking),redLines:redSummary(answers),
    eliminated:ranking.filter(r=>r.eliminated).map(r=>({name:r.name,percent:r.percent,reasons:r.redLines.map(x=>x.reason)})),
    allEliminated:ranking.every(r=>r.eliminated),
    winner:revealNow&&winner?{candidate:winner.candidate,name:winner.candidate===REVEAL.candidate?REVEAL.name:winner.name,
      displayName:winner.name,party:winner.party,photo:winner.photo,percent:winner.percent,eliminated:winner.eliminated}:null};
  if(revealNow)out.reveal={...REVEAL,winnerIsX:!!winner&&winner.candidate===REVEAL.candidate};
  return out;
}
function shuffledIndexes(n){const a=Array.from({length:n},(_,i)=>i);for(let i=a.length-1;i>0;i--){const j=crypto.randomInt(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
function makeOptionOrders(){return ORDER.map(q=>shuffledIndexes(q.options.length))}
function publicGame(g,meId){
  const me=g.players.get(meId);
  const bundle=p=>{const revealed=['blockResult','midpoint2','finished'].includes(g.phase);const b=resultBundle(p.answers,revealed);return {name:p.name,orientation:b.orientation,redLines:b.redLines,allEliminated:b.allEliminated,winner:b.winner,reveal:b.reveal||null,
    ranking:b.ranking.map(r=>({candidate:r.candidate,name:r.name,party:r.party,photo:r.photo,mystery:r.mystery,percent:r.percent,points:r.points,max:r.max,eliminated:r.eliminated,reasons:r.redLines.map(x=>x.reason)}))}};
  const stagePhases=['midpoint','blockResult','midpoint2'];
  return {code:g.code,phase:g.phase,index:g.index,total:ORDER.length,baseTotal:BASE_SIZE,sessionSize:SESSION_SIZE,
    session:sessionOfIndex(Math.min(g.index,ORDER.length-1)),block:g.index<BASE_SIZE?1:2,
    question:g.phase==='question'?publicQuestion(ORDER[g.index],g.optionOrders&&g.optionOrders[g.index]):null,
    players:[...g.players.values()].map(p=>({id:p.id,name:p.name,isHost:p.id===g.hostId,answered:Object.keys(p.answers).length,done:p.done})),
    me:me?{id:me.id,name:me.name,isHost:me.id===g.hostId,answers:me.answers,done:me.done}:null,
    midpoint:stagePhases.includes(g.phase)?[...g.players.values()].map(bundle):null,
    myMidpoint:(stagePhases.includes(g.phase)&&me)?bundle(me):null,
    results:(g.phase==='finished'||g.phase==='blockResult')?[...g.players.values()].map(bundle):null,
    myResult:((g.phase==='finished'||g.phase==='blockResult')&&me)?bundle(me):null};
}
function publicQuestion(q,order){const indexes=order||shuffledIndexes(q.options.length);return {id:q.id,theme:q.theme,question:q.question,block:blockOf(q),budget:q.budget||null,options:indexes.map(i=>({value:i,label:q.options[i].label,budgetNote:q.options[i].budgetNote||null}))}}
const server=http.createServer(async(req,res)=>{
  const url=new URL(req.url,'http://x');
  try{
    if(url.pathname==='/'||url.pathname==='/index.html'){res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});return res.end(fs.readFileSync(path.join(__dirname,'public','index.html')))}
    if(url.pathname.startsWith('/photos/')){const f=path.basename(url.pathname);
      if(!/^[a-z-]+\.jpg$/.test(f))return json(res,404,{error:'Introuvable'});
      const fp=path.join(__dirname,'public','photos',f);
      if(!fs.existsSync(fp))return json(res,404,{error:'Photo introuvable'});
      res.writeHead(200,{'Content-Type':'image/jpeg','Cache-Control':'public, max-age=86400'});return res.end(fs.readFileSync(fp))}
    if(url.pathname==='/health')return json(res,200,{ok:true,candidates:DATA.candidates.length,questions:DATA.questions.length,games:games.size});
    if(url.pathname==='/api/data')return json(res,200,{candidates:DATA.candidates,questions:ORDER.map((q,i)=>({...publicQuestion(q),session:sessionOfIndex(i)})),sessionSize:SESSION_SIZE,baseTotal:BASE_SIZE,total:ORDER.length,disclaimer:DATA.disclaimer,updated:DATA.updated});
    if(url.pathname==='/api/score'&&req.method==='POST'){const b=await body(req);return json(res,200,resultBundle(b.answers||{},!!b.final))}
    if(url.pathname==='/api/create'&&req.method==='POST'){const b=await body(req);const code=code4();const pid=id(),token=id();
      const g={code,hostId:pid,phase:'lobby',index:0,optionOrders:makeOptionOrders(),players:new Map([[pid,{id:pid,token,name:cleanName(b.name),answers:{},done:false}]])};games.set(code,g);
      return json(res,200,{code,playerId:pid,token,state:publicGame(g,pid)})}
    if(url.pathname==='/api/join'&&req.method==='POST'){const b=await body(req);const g=games.get(String(b.code||'').toUpperCase());
      if(!g)return json(res,404,{error:'Partie introuvable, demande un nouveau lien à l’hôte'});
      if(g.phase!=='lobby')return json(res,409,{error:'Partie déjà commencée'});
      if(g.players.size>=30)return json(res,409,{error:'Partie complète (30 joueurs)'});
      const pid=id(),token=id();g.players.set(pid,{id:pid,token,name:cleanName(b.name),answers:{},done:false});
      return json(res,200,{code:g.code,playerId:pid,token,state:publicGame(g,pid)})}
    // authenticated game actions
    const b=req.method==='POST'?await body(req):{};
    const code=String(url.searchParams.get('code')||b.code||'').toUpperCase();
    const g=games.get(code);
    if(url.pathname.startsWith('/api/game')){
      if(!g)return json(res,404,{error:'Partie introuvable'});
      const pid=url.searchParams.get('playerId')||b.playerId, token=url.searchParams.get('token')||b.token;
      const p=g.players.get(pid);
      if(!p||p.token!==token)return json(res,401,{error:'Session invalide'});
      if(url.pathname==='/api/game/state')return json(res,200,{state:publicGame(g,pid)});
      if(url.pathname==='/api/game/start'){if(pid!==g.hostId)return json(res,403,{error:'Seul l’hôte peut lancer'});g.phase='question';g.index=0;return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/answer'){if(g.phase!=='question')return json(res,409,{error:'Pas de question en cours'});
        const q=ORDER[g.index];const opt=Number(b.option);
        if(!(opt>=0&&opt<q.options.length))return json(res,400,{error:'Réponse invalide'});
        const wantRed=!!(b.redhibitory||b.red);
        if(wantRed){ // transfert : un seul rédhibitoire par bloc de 36
          for(const other of ORDER)if(other.id!==q.id&&blockOf(other)===blockOf(q)&&p.answers[other.id])p.answers[other.id].redhibitory=false;
        }
        p.answers[q.id]={option:opt,important:!!b.important&&!wantRed,redhibitory:wantRed};return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/next'){if(pid!==g.hostId)return json(res,403,{error:'Seul l’hôte peut avancer'});
        if(g.phase==='midpoint'){g.phase='question';g.index=SESSION_SIZE}
        else if(g.phase==='blockResult'){g.phase='question';g.index=BASE_SIZE} // hôte lance l'extension
        else if(g.phase==='midpoint2'){g.phase='question';g.index=BASE_SIZE+SESSION_SIZE}
        else if(g.phase!=='question')return json(res,409,{error:'Pas de question en cours'});
        else if(g.index===SESSION_SIZE-1){g.phase='midpoint'}
        else if(g.index===BASE_SIZE-1){g.phase='blockResult'} // résultat au bout des 36 premières
        else if(g.index===BASE_SIZE+SESSION_SIZE-1){g.phase='midpoint2'}
        else if(g.index>=ORDER.length-1){g.phase='finished';for(const pl of g.players.values())pl.done=true}
        else g.index++;
        return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/finish'){if(pid!==g.hostId)return json(res,403,{error:'Seul l’hôte peut terminer'});
        if(g.phase!=='blockResult')return json(res,409,{error:'On ne peut terminer ici qu’au résultat des 36 premières questions'});
        g.phase='finished';for(const pl of g.players.values())pl.done=true;
        return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/reset'){if(pid!==g.hostId)return json(res,403,{error:'Seul l’hôte peut relancer'});
        g.phase='lobby';g.index=0;g.optionOrders=makeOptionOrders();for(const pl of g.players.values()){pl.answers={};pl.done=false}
        return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/detail'){return json(res,200,resultBundle(p.answers,['blockResult','midpoint2','finished'].includes(g.phase)||Object.keys(p.answers).length>=BASE_SIZE))}
    }
    json(res,404,{error:'Introuvable'});
  }catch(e){console.error(e);json(res,500,{error:'Erreur serveur'})}
});
if(require.main===module)server.listen(PORT,()=>console.log('Pour qui tu vas voter ? sur le port',PORT));
module.exports={server,scoreAnswers,resultBundle,orientation,sanitizeAnswers,blockOf,shuffledIndexes,publicQuestion,DATA,ORDER,SESSION_SIZE,BASE_SIZE,EXTENSION_SIZE};
