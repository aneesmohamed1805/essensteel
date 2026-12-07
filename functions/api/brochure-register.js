// Cloudflare Pages Function. Delivery credentials are configured separately in Pages.
import {brochures,downloadURL} from '../../lib/brochure-access.js';
const reply=(data,status=200)=>new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});
export async function onRequestPost({request,env}){
 const origin=new URL(request.url).origin;
 if(request.headers.get('Origin')!==origin)return reply({error:'Please submit this form from the Essen Steel website.'},403);
 if(!request.headers.get('Content-Type')?.startsWith('application/json'))return reply({error:'Invalid request format.'},415);
 const text=await request.text();if(text.length>6000)return reply({error:'The submitted details are too long.'},413);
 let data;try{data=JSON.parse(text);}catch{return reply({error:'Invalid request.'},400);}
 if(data.website)return reply({error:'Please contact the sales team for assistance.'},400);
 const clean=(key,max)=>typeof data[key]==='string'?data[key].trim().replace(/[\r\n\u0000-\u001f]/g,' ').slice(0,max):'';
 const name=clean('name',100),company=clean('company',180),email=clean('email',254),mobile=clean('mobile',30).replace(/[\s()-]/g,''),country=clean('country',80),id=clean('brochure',100);
 if(!name||!company||!country||!Object.hasOwn(brochures,id)||!/^\S+@\S+\.\S+$/.test(email)||!/^\+[1-9]\d{6,14}$/.test(mobile))return reply({error:'Complete your name, company, email, country and mobile number with country code.'},400);
 if(!env.MAILGUN_API_KEY||!env.MAILGUN_DOMAIN||!env.BROCHURE_DOWNLOAD_SECRET)return reply({error:'Brochure registration is temporarily unavailable. Please call +971 2 510 9000 or email sales@essensteel.com.'},503);
 if(!/^[a-zA-Z0-9.-]+$/.test(env.MAILGUN_DOMAIN))return reply({error:'Please contact the sales team.'},503);
 const base=env.MAILGUN_API_BASE||'https://api.mailgun.net';
 if(!['https://api.mailgun.net','https://api.eu.mailgun.net'].includes(base))return reply({error:'Please contact the sales team.'},503);
 const payload=new FormData();
 payload.set('from',env.MAILGUN_FROM||`Essen Steel Website <website@${env.MAILGUN_DOMAIN}>`);
 payload.set('to',env.BROCHURE_LEADS_TO||'sales@essensteel.com');
 payload.set('h:Reply-To',email);
 payload.set('subject','Brochure registration: '+brochures[id]);
 payload.set('text',`Brochure: ${brochures[id]}\nName: ${name}\nCompany: ${company}\nEmail: ${email}\nMobile: ${mobile}\nCountry: ${country}\nSource: ${origin}\nPurpose: brochure fulfilment and relevant product enquiries. No newsletter subscription requested.`);
 try{
  const sent=await fetch(`${base}/v3/${env.MAILGUN_DOMAIN}/messages`,{method:'POST',headers:{Authorization:'Basic '+btoa('api:'+env.MAILGUN_API_KEY)},body:payload});
  if(!sent.ok)return reply({error:'Your registration could not be delivered. Please contact the sales team.'},502);
 }catch{return reply({error:'Your registration could not be delivered. Please contact the sales team.'},502);}
 return reply({download:await downloadURL(id,env.BROCHURE_DOWNLOAD_SECRET)});
}
export function onRequestGet(){return reply({error:'Submit the brochure registration form to request access.'},405);}
