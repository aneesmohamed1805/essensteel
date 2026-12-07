import {brochures,verifyDownload} from '../../lib/brochure-access.js';
export async function onRequest(context){
 const url=new URL(context.request.url);
 const match=url.pathname.match(/^\/documents\/([a-z0-9-]+)\.pdf$/);
 if(!match||!Object.hasOwn(brochures,match[1]))return context.next();
 const id=match[1];
 const allowed=await verifyDownload(id,url,context.env.BROCHURE_DOWNLOAD_SECRET);
 if(!allowed)return new Response(null,{status:302,headers:{Location:`/brochures/${id}/`,'Cache-Control':'no-store','X-Robots-Tag':'noindex, nofollow'}});
 const response=await context.next();
 const secured=new Response(response.body,response);
 secured.headers.set('Cache-Control','private, no-store');
 secured.headers.set('Content-Disposition',`attachment; filename="${id}.pdf"`);
 return secured;
}
