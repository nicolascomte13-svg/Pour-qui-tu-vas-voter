'use strict';
const http=require('http'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const PORT=process.env.PORT||3000;
const DATA=JSON.parse(fs.readFileSync(path.join(__dirname,'data.json'),'utf8'));
const games=new Map();
const id=()=>crypto.randomBytes(8).toString('hex');
const code4=()=>{let c;do{c=Array.from({length:4},()=>'ABCDEFGHJKLMNPQRSTUVWXYZ'[Math.floor(Math.random()*24)]).join('')}while(games.has(c));return c};
function json(res,code,obj){res.writeHead(code,{'Content-Type':'application/json; charset=utf-8'});res.end(JSON.stringify(obj))}
function body(req){return new Promise(r=>{let d='';req.on('data',c=>d+=c);req.on('end',()=>{try{r(JSON.parse(d||'{}'))}catch{r({})}})})}
function cleanName(n){return String(n||'Joueur').trim().slice(0,24)||'Joueur'}
// Scoring: option.scores[candidateId] = 1 exact, 0.5 proche, 0 contraire, absent/null = non prononcé (exclu du dénominateur)
function scoreAnswers(answers){ // answers: {questionId:{option:idx, important:bool}}
  const out={};
  for(const cand of DATA.candidates){
    let pts=0,max=0,details=[];
    for(const q of DATA.questions){
      const a=answers[q.id]; if(!a) continue;
      const opt=q.options[a.option]; if(!opt) continue;
      const s=opt.scores?opt.scores[cand.id]:null;
      const w=a.important?2:1;
      if(s===null||s===undefined){details.push({qid:q.id,theme:q.theme,question:q.question,choice:opt.label,status:'non prononcé',points:null,position:(q.positions&&q.positions[cand.id])||'Position publique non retrouvée'});continue}
      pts+=s*w; max+=w;
      details.push({qid:q.id,theme:q.theme,question:q.question,choice:opt.label,status:s===1?'accord':s===0.5?'proche':'désaccord',points:s*w,position:(q.positions&&q.positions[cand.id])||''});
    }
    out[cand.id]={candidate:cand.id,name:cand.name,party:cand.party,points:Math.round(pts*10)/10,max,percent:max?Math.round(1000*pts/max)/10:0,details};
  }
  return Object.values(out).sort((a,b)=>b.percent-a.percent||b.points-a.points);
}
function publicGame(g,meId){
  const me=g.players.get(meId);
  return {code:g.code,phase:g.phase,index:g.index,total:DATA.questions.length,
    question:g.phase==='question'?publicQuestion(DATA.questions[g.index]):null,
    players:[...g.players.values()].map(p=>({id:p.id,name:p.name,isHost:p.id===g.hostId,answered:Object.keys(p.answers).length,done:p.done})),
    me:me?{id:me.id,name:me.name,isHost:me.id===g.hostId,answers:me.answers,done:me.done}:null,
    results:g.phase==='finished'?[...g.players.values()].map(p=>({name:p.name,ranking:scoreAnswers(p.answers).map(r=>({name:r.name,percent:r.percent,points:r.points,max:r.max}))})):null};
}
function publicQuestion(q){return {id:q.id,theme:q.theme,question:q.question,options:q.options.map(o=>o.label)}}
const server=http.createServer(async(req,res)=>{
  const url=new URL(req.url,'http://x');
  try{
    if(url.pathname==='/'||url.pathname==='/index.html'){res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'});return res.end(fs.readFileSync(path.join(__dirname,'public','index.html')))}
    if(url.pathname==='/health')return json(res,200,{ok:true,candidates:DATA.candidates.length,questions:DATA.questions.length,games:games.size});
    if(url.pathname==='/api/data')return json(res,200,{candidates:DATA.candidates,questions:DATA.questions.map(publicQuestion),disclaimer:DATA.disclaimer,updated:DATA.updated});
    if(url.pathname==='/api/score'&&req.method==='POST'){const b=await body(req);return json(res,200,{ranking:scoreAnswers(b.answers||{})})}
    if(url.pathname==='/api/create'&&req.method==='POST'){const b=await body(req);const code=code4();const pid=id(),token=id();
      const g={code,hostId:pid,phase:'lobby',index:0,players:new Map([[pid,{id:pid,token,name:cleanName(b.name),answers:{},done:false}]])};games.set(code,g);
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
        const q=DATA.questions[g.index];const opt=Number(b.option);
        if(!(opt>=0&&opt<q.options.length))return json(res,400,{error:'Réponse invalide'});
        p.answers[q.id]={option:opt,important:!!b.important};return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/next'){if(pid!==g.hostId)return json(res,403,{error:'Seul l’hôte peut avancer'});
        if(g.index>=DATA.questions.length-1){g.phase='finished';for(const pl of g.players.values())pl.done=true}
        else g.index++;
        return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/reset'){if(pid!==g.hostId)return json(res,403,{error:'Seul l’hôte peut relancer'});
        g.phase='lobby';g.index=0;for(const pl of g.players.values()){pl.answers={};pl.done=false}
        return json(res,200,{state:publicGame(g,pid)})}
      if(url.pathname==='/api/game/detail'){return json(res,200,{ranking:scoreAnswers(p.answers)})}
    }
    json(res,404,{error:'Introuvable'});
  }catch(e){console.error(e);json(res,500,{error:'Erreur serveur'})}
});
if(require.main===module)server.listen(PORT,()=>console.log('Pour qui tu vas voter ? sur le port',PORT));
module.exports={server,scoreAnswers,DATA};
