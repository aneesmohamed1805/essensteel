(() => {
 document.querySelectorAll('[data-brochure-form]').forEach(form=>{
  form.addEventListener('submit',async event=>{
   event.preventDefault();
   const status=form.querySelector('[role="status"]');
   const button=form.querySelector('button[type="submit"]');
   const data=Object.fromEntries(new FormData(form));
   data.mobile=String(data.mobile||'').replace(/[\s()-]/g,'');
   if(!/^\+[1-9]\d{6,14}$/.test(data.mobile)){
    status.textContent='Enter your mobile number with its country code, for example +971501234567.';
    form.querySelector('[name="mobile"]').focus();return;
   }
   if(!form.reportValidity())return;
   data.brochure=form.dataset.brochure;
   button.disabled=true;status.textContent='Submitting your brochure request…';
   try{
    const response=await fetch('/api/brochure-register',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
    const result=await response.json();
    if(!response.ok||!result.download)throw new Error(result.error||'We could not complete your request. Please contact the sales team.');
    const url=new URL(result.download,location.origin);
    if(url.origin!==location.origin||!url.pathname.startsWith('/documents/'))throw new Error('Please contact the sales team for the brochure.');
    status.textContent='Thank you. Your brochure is ready.';
    const area=form.querySelector('.cp-download-result');area.hidden=false;
    const link=document.createElement('a');link.className='button';link.href=url.pathname+url.search;link.download='';link.textContent='Download your brochure ↓';
    area.replaceChildren(link);link.focus();
   }catch(error){status.textContent=error.message||'We could not complete your request. Please contact the sales team.';}
   finally{button.disabled=false;}
  });
 });
})();
