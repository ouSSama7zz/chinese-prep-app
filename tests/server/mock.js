// Stand-in for Supabase's REST API: POST /rest/v1/rpc/<fn> runs public.<fn>(named args) as service_role.
const http=require('http'),{Pool}=require('pg');
const pool=new Pool({host:'127.0.0.1',user:'postgres',password:'pw',database:'t2'});
http.createServer((q,r)=>{let b='';q.on('data',d=>b+=d);q.on('end',async()=>{
 const m=q.url.match(/^\/rest\/v1\/rpc\/(\w+)$/);
 if(q.headers.apikey!=='sb_secret_test'||q.headers.authorization){r.statusCode=401;return r.end('{"message":"bad key"}')}
 if(!m){r.statusCode=404;return r.end('{}')}
 const a=JSON.parse(b||'{}'),ks=Object.keys(a);
 const c=await pool.connect();
 try{await c.query('set role service_role');
  const x=await c.query(`select public.${m[1]}(${ks.map((k,i)=>`${k} => $${i+1}`).join(',')}) as r`,ks.map(k=>a[k]));
  r.setHeader('Content-Type','application/json');r.end(JSON.stringify(x.rows[0].r))}
 catch(e){r.statusCode=e.code==='42883'?404:400;r.end(JSON.stringify({code:e.code,message:e.message}))}
 finally{await c.query('reset role').catch(()=>{});c.release()}})}).listen(8078,()=>console.log('mock up'));
