(() => {
 const form=document.querySelector('#quote-form');
 if(!form)return;
 const params=new URLSearchParams(location.search);
 const product=params.get('product');
 const selector=form.elements.namedItem('Product');
 if(product&&[...selector.options].some(option=>option.value===product))selector.value=product;
 if(params.get('request')==='datasheet'){
  document.querySelector('#quote h2').textContent='Request a Data Sheet';
  form.elements.namedItem('Enquiry type').value='Data sheet request';
  form.elements.namedItem('Specification').value='Please send the current product data sheet'+(product?' for '+product:'')+'.';
 }
 form.addEventListener('submit',async event=>{
  event.preventDefault();
  if(!form.reportValidity())return;
  const button=form.querySelector('[type="submit"]');
  const status=form.querySelector('[role="status"]');
  button.disabled=true;status.textContent='Sending your enquiry…';
  try{
   const response=await fetch('/api/contact-enquiry',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(form)))});
   const result=await response.json();
   if(!response.ok||!result.sent)throw new Error(result.error||'We could not send your enquiry. Please contact the sales team.');
   status.textContent='Thank you. Your enquiry has been sent to Essen Steel.';
   form.reset();
   if(product&&[...selector.options].some(option=>option.value===product))selector.value=product;
   if(params.get('request')==='datasheet')form.elements.namedItem('Enquiry type').value='Data sheet request';
  }catch(error){status.textContent=error.message||'Please call +971 2 510 9000 for assistance.';}
  finally{button.disabled=false;}
 });
})();
