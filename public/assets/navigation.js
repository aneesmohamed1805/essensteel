(() => {
 const header = document.querySelector('.site-header');
 if (!header) return;
 const trigger = header.querySelector('.menu-toggle');
 const nav = header.querySelector('.main-navigation');
 const label = trigger?.querySelector('.menu-toggle-label');
 const mobile = window.matchMedia('(max-width: 900px)');
 const menus = [...header.querySelectorAll('.mega-menu')];
 const closeOthers = current => menus.forEach(menu => { if (menu !== current) menu.open = false; });
 const setExpanded = expanded => {
  if (!trigger || !nav) return;
  trigger.setAttribute('aria-expanded', String(expanded));
  nav.classList.toggle('is-open', expanded);
  label.textContent = expanded ? 'Close' : 'Menu';
  if (!expanded) closeOthers(null);
 };
 if (trigger && nav) {
  header.classList.add('nav-ready');
  trigger.addEventListener('click', () => setExpanded(trigger.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', event => {
   if (mobile.matches && event.target.closest('a')) setExpanded(false);
  });
  mobile.addEventListener('change', () => setExpanded(false));
 }
 menus.forEach(menu => {
  menu.addEventListener('toggle', () => { if (menu.open) closeOthers(menu); });
 });
 document.addEventListener('pointerdown', event => {
  if (!header.contains(event.target)) { closeOthers(null); setExpanded(false); }
 });
 document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  if (mobile.matches && trigger?.getAttribute('aria-expanded') === 'true') {
   setExpanded(false); trigger.focus(); return;
  }
  const open = menus.find(menu => menu.open);
  if (open) { open.open = false; open.querySelector('summary').focus(); }
 });
 header.addEventListener('focusout', () => {
  setTimeout(() => {
   if (!header.contains(document.activeElement)) { closeOthers(null); setExpanded(false); }
  }, 0);
 });
})();
