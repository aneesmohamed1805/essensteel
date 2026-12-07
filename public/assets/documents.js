(() => {
 const search=document.querySelector('#document-search');
 if(!search)return;
 const cards=[...document.querySelectorAll('[data-document]')];
 const filters=[...document.querySelectorAll('[data-document-filter]')];
 let category='all';
 function update(){
  const query=search.value.trim().toLocaleLowerCase();
  let count=0;
  cards.forEach(card=>{
   const match=(category==='all'||card.dataset.category===category)&&card.textContent.toLocaleLowerCase().includes(query);
   card.hidden=!match;
   if(match)count++;
  });
  document.querySelectorAll('[data-document-section]').forEach(section=>{section.hidden=![...section.querySelectorAll('[data-document]')].some(card=>!card.hidden);});
  document.querySelector('.ed-filter-result').textContent=count+' document'+(count===1?'':'s');
  document.querySelector('#document-empty').hidden=count!==0;
 }
 search.addEventListener('input',update);
 filters.forEach(button=>button.addEventListener('click',()=>{
  category=button.dataset.documentFilter;
  filters.forEach(other=>other.setAttribute('aria-pressed',String(other===button)));
  update();
 }));
})();
