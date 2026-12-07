const reply=(data,status=200)=>new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});
export async function onRequestPost({request,env}){
 const origin=new URL(request.url).origin;
 if(request.headers.get('Origin')!==origin)return reply({error:'Please submit the form from the Essen Steel website.'},403);
 if(!request.headers.get('Content-Type')?.startsWith('application/json'))return reply({error:'Invalid request format.'},415);
 const text=await request.text();if(text.length>10000)return reply({error:'Please shorten the enquiry details.'},413);
 let data;try{data=JSON.parse(text);}catch{return reply({error:'Invalid request.'},400);}
 if(data.website)return reply({error:'Please contact the sales team for assistance.'},400);
 const limits={'Name':100,'Company':180,'Work email':254,'Product':180,'Quantity':100,'Delivery destination':180,'Required delivery date':10,'Mobile':30,'Specification':4000,'Enquiry type':50};
 const clean={};for(const [key,max] of Object.entries(limits))clean[key]=typeof data[key]==='string'?data[key].trim().replace(/\u0000/g,'').slice(0,max):'';
 if(!clean.Name||!clean.Company||!/^\S+@\S+\.\S+$/.test(clean['Work email'])||!clean.Product||!clean.Specification)return reply({error:'Complete your name, company, email, product and specification details.'},400);
 if(/[\r\n]/.test(clean['Work email']))return reply({error:'Enter a valid email address.'},400);
 if(clean['Required delivery date']&&!/^\d{4}-\d{2}-\d{2}$/.test(clean['Required delivery date']))return reply({error:'Check the required delivery date.'},400);
 if(!env.MAILGUN_API_KEY||!env.MAILGUN_DOMAIN)return reply({error:'Online enquiries are temporarily unavailable. Please call +971 2 510 9000 or email sales@essensteel.com.'},503);
 if(!/^[a-zA-Z0-9.-]+$/.test(env.MAILGUN_DOMAIN))return reply({error:'Please contact the sales team.'},503);
 const base=env.MAILGUN_API_BASE||'https://api.mailgun.net';
 if(!['https://api.mailgun.net','https://api.eu.mailgun.net'].includes(base))return reply({error:'Please contact the sales team.'},503);
 const mail=new FormData();
 mail.set('from',env.MAILGUN_FROM||`Essen Steel Website <website@${env.MAILGUN_DOMAIN}>`);
 mail.set('to',env.ENQUIRIES_TO||'sales@essensteel.com');
 mail.set('h:Reply-To',clean['Work email']);
 mail.set('subject',clean['Enquiry type']==='Data sheet request'?'Essen Steel product data sheet request':'Essen Steel quote enquiry');
 mail.set('text',Object.entries(clean).filter(([,value])=>value).map(([key,value])=>`${key}: ${value}`).join('\n\n')+`\n\nSource: ${origin}`);
 try{
  const result=await fetch(`${base}/v3/${env.MAILGUN_DOMAIN}/messages`,{method:'POST',headers:{Authorization:'Basic '+btoa('api:'+env.MAILGUN_API_KEY)},body:mail});
  if(!result.ok)return reply({error:'Your enquiry could not be delivered. Please contact the sales team.'},502);
 }catch{return reply({error:'Your enquiry could not be delivered. Please contact the sales team.'},502);}
 return reply({sent:true});
}
export function onRequestGet(){return reply({error:'Submit the enquiry form to send a request.'},405);}
