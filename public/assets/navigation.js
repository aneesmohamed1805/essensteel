(() => {
 const header = document.querySelector('.site-header');
 if (!header) return;
 const menus = [...header.querySelectorAll('.mega-menu')];
 const closeOthers = current => menus.forEach(menu => { if(menu !== current) menu.open = false; });
 menus.forEach(menu => {
  menu.addEventListener('toggle', () => { if(menu.open) closeOthers(menu); });
 });
 document.addEventListener('pointerdown', event => { if(!header.contains(event.target)) closeOthers(null); });
 document.addEventListener('keydown', event => {
  if(event.key !== 'Escape') return;
  const open = menus.find(menu => menu.open);
  if(open) { open.open = false; open.querySelector('summary').focus(); }
 });
 header.addEventListener('focusout', () => {
  setTimeout(() => { if(!header.contains(document.activeElement)) closeOthers(null); }, 0);
 });
})();