const http=require('http'),fs=require('fs'),path=require('path');
process.env.SUPABASE_URL='http://127.0.0.1:8078';process.env.SUPABASE_SECRET_KEY='sb_secret_test';process.env.ADMIN_KEY='test-admin-key-123';
const ROOT=process.env.ROOT||path.resolve(__dirname,'..','..');
const types={'.html':'text/html; charset=utf-8','.mp3':'audio/mpeg','.js':'text/javascript'};
http.createServer(async(q,r)=>{const u=new URL(q.url,'http://x');
 if(u.pathname.startsWith('/api/')){const f=ROOT+'/api/'+path.basename(u.pathname)+'.js';if(!fs.existsSync(f)){r.statusCode=404;return r.end()}
  q.headers['x-forwarded-for']=q.headers['x-forwarded-for']||'1.2.3.4';return require(f)(q,r)}
 let p=u.pathname=='/'?'/index.html':u.pathname;if(!path.extname(p))p+='.html';const f=path.join(ROOT,path.normalize(p));
 if(!f.startsWith(ROOT)||!fs.existsSync(f)){r.statusCode=404;return r.end('nf')}
 r.setHeader('Content-Type',types[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(r)}).listen(+(process.env.PORT||8080),()=>console.log('up'));

