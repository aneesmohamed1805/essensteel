(() => {
 const copy={GCC:'UAE & GCC — start with the project location, applicable standard and delivery requirements.',Asia:'Asia — including India in the company’s supplied product literature. Discuss the destination and product scope.',Europe:'Europe & UK — identify the applicable product standard and documentary requirements.',Africa:'Africa — North Africa and South Africa are identified in the supplied product literature.', 'North America':'North America — USA and Canada are identified in the supplied product literature.',Oceania:'Australia — identified in the supplied product literature. Confirm the requirements for your order.'};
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
