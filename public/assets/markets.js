(() => {
 const copy={GCC:'UAE & GCC. Start with the project location, applicable standard and delivery requirements.',Asia:'Asia. India is identified in Essen’s product literature. Discuss the destination and product scope.',Europe:'Europe & UK. Identify the applicable product standard and documentary requirements.',Africa:'Africa. North Africa and South Africa are identified in Essen’s product literature.', 'North America':'North America. USA and Canada are identified in Essen’s product literature.',Oceania:'Australia. Confirm the requirements and documents for your order.'};
 document.querySelectorAll('[data-market-map]').forEach(map=>{
  const buttons=[...map.querySelectorAll('[data-region]')];
  buttons.forEach(button=>button.addEventListener('click',()=>{
   const region=button.dataset.region;
   buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
   map.querySelectorAll('[data-continent]').forEach(shape=>{
    const selected=region==='GCC'?['ARE','SAU','OMN','KWT','QAT','BHR'].includes(shape.dataset.iso):shape.dataset.continent===region;
    shape.classList.toggle('map-highlight',selected);
   });
   map.querySelector('.cp-map-caption').textContent=copy[region];
  }));
 });
})();
