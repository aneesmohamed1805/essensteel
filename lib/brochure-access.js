export const brochures={
 'company-brochure':'Company Brochure','lrpc-brochure':'LRPC Strands','acsr-brochure':'ACSR Steel Core Wire & Strand','as-wire-brochure':'Aluminium-Clad Steel Wire','cable-armouring-brochure':'Cable Armouring Galvanised Wire','cold-drawn-brochure':'Cold Drawn Steel Wire','galvanised-brochure':'Hot-Dip Galvanised Steel Wire','pc-wire-brochure':'PC Wire','submarine-brochure':'Submarine Cable Armouring Wire'
};
const encoder=new TextEncoder();
const key=secret=>crypto.subtle.importKey('raw',encoder.encode(secret),{name:'HMAC',hash:'SHA-256'},false,['sign','verify']);
export async function downloadURL(id,secret,now=Math.floor(Date.now()/1000)){
 const expires=now+1800;
 const bytes=new Uint8Array(await crypto.subtle.sign('HMAC',await key(secret),encoder.encode(`${id}.${expires}`)));
 const signature=Array.from(bytes,x=>x.toString(16).padStart(2,'0')).join('');
 return `/documents/${id}.pdf?expires=${expires}&signature=${signature}`;
}
export async function verifyDownload(id,url,secret,now=Math.floor(Date.now()/1000)){
 if(!secret||!Object.hasOwn(brochures,id))return false;
 const expires=url.searchParams.get('expires'),signature=url.searchParams.get('signature');
 if(!/^\d{10}$/.test(expires||'')||!/[0-9a-f]{64}/.test(signature||'')||signature.length!==64)return false;
 if(Number(expires)<now||Number(expires)>now+3600)return false;
 const bytes=Uint8Array.from(signature.match(/../g),x=>parseInt(x,16));
 return crypto.subtle.verify('HMAC',await key(secret),bytes,encoder.encode(`${id}.${expires}`));
}
