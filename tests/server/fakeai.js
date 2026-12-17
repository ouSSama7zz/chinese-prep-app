// test only: stand-in for the Claude API; records each request
const real=global.fetch;
global.fetch=async(u,o)=>{if(String(u).startsWith('https://api.anthropic.com/')){const b=JSON.parse(o.body);require('fs').writeFileSync('/tmp/ai_req.json',JSON.stringify({headers:o.headers,body:b},null,1));
 const q=b.messages[b.messages.length-1].content;return new Response(JSON.stringify({content:[{type:'text',text:'Hello! To type pinyin, put a **space** between syllables:\n- ni3 hao3\n- nǐ hǎo\n(you asked: '+q+')'}]}),{status:200,headers:{'content-type':'application/json'}})}
 return real(u,o)};
