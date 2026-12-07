(() => {
 const section=document.querySelector('[data-contact-map]');
 if(!section)return;
 const fallback=section.querySelector('iframe');
 const canvas=section.querySelector('[data-map-canvas]');
 const position={lat:24.7463347,lng:54.752866};
 const styles=[
  {elementType:'geometry',stylers:[{color:'#e8e6e0'}]},
  {elementType:'labels.text.fill',stylers:[{color:'#343633'}]},
  {elementType:'labels.text.stroke',stylers:[{color:'#f7f6f2'}]},
  {featureType:'poi',elementType:'labels',stylers:[{visibility:'off'}]},
  {featureType:'poi.park',elementType:'geometry',stylers:[{color:'#d5d9c8'}]},
  {featureType:'transit',stylers:[{visibility:'off'}]},
  {featureType:'road',elementType:'geometry',stylers:[{color:'#ffffff'}]},
  {featureType:'road',elementType:'geometry.stroke',stylers:[{color:'#d5d2ca'}]},
  {featureType:'road.highway',elementType:'geometry.fill',stylers:[{color:'#edb17f'}]},
  {featureType:'road.highway',elementType:'geometry.stroke',stylers:[{color:'#d6925c'}]},
  {featureType:'water',elementType:'geometry',stylers:[{color:'#c4cdd0'}]},
  {featureType:'water',elementType:'labels.text.fill',stylers:[{color:'#566064'}]}
 ];
 const restore=()=>{canvas.hidden=true;fallback.hidden=false;};
 function initialise(){
  canvas.hidden=false;
  const map=new google.maps.Map(canvas,{center:position,zoom:15,styles,gestureHandling:'cooperative',mapTypeControl:false,streetViewControl:false,fullscreenControl:true,zoomControl:false,cameraControl:false,keyboardShortcuts:true,backgroundColor:'#e8e6e0'});
  const traffic=new google.maps.TrafficLayer();
  const toolbar=document.createElement('div');
  toolbar.className='essen-map-controls';
  toolbar.setAttribute('role','group');toolbar.setAttribute('aria-label','Map controls');
  function control(label,action,toggle=false){
   const button=document.createElement('button');button.type='button';button.textContent=label;
   if(toggle)button.setAttribute('aria-pressed','false');
   button.addEventListener('click',()=>action(button));toolbar.append(button);return button;
  }
  control('+',()=>map.setZoom(Math.min(20,(map.getZoom()||15)+1))).setAttribute('aria-label','Zoom in');
  control('−',()=>map.setZoom(Math.max(3,(map.getZoom()||15)-1))).setAttribute('aria-label','Zoom out');
  control('Traffic',button=>{const enabled=!traffic.getMap();traffic.setMap(enabled?map:null);button.setAttribute('aria-pressed',String(enabled));},true);
  const satellite=control('Satellite',button=>{const enabled=map.getMapTypeId()!=='satellite';map.setMapTypeId(enabled?'satellite':'roadmap');button.setAttribute('aria-pressed',String(enabled));},true);
  control('Reset',()=>{map.setCenter(position);map.setZoom(15);map.setMapTypeId('roadmap');satellite.setAttribute('aria-pressed','false');});
  map.controls[google.maps.ControlPosition.TOP_LEFT].push(toolbar);
  const content=document.createElement('div');
  content.className='essen-map-info';
  const title=document.createElement('strong');title.textContent='Essen Steel Industry LLC';
  const address=document.createElement('p');address.textContent='Kizad A · Al Taweelah · Abu Dhabi, UAE';
  const directions=document.createElement('a');directions.href=section.querySelector('[data-map-directions]').href;directions.target='_blank';directions.rel='noopener';directions.textContent='Get directions';
  content.append(title,address,directions);
  const info=new google.maps.InfoWindow({content,position});
  class EssenPin extends google.maps.OverlayView{
   onAdd(){
    this.pin=document.createElement('button');this.pin.type='button';this.pin.className='essen-map-pin';this.pin.setAttribute('aria-label','Essen Steel factory. Show location details');
    const logo=document.createElement('img');logo.src='/assets/logo.webp';logo.alt='Essen Steel';logo.width=110;logo.height=57;this.pin.append(logo);
    this.pin.addEventListener('click',()=>info.open({map}));
    google.maps.OverlayView.preventMapHitsAndGesturesFrom(this.pin);
    this.getPanes().floatPane.append(this.pin);
   }
   draw(){const point=this.getProjection().fromLatLngToDivPixel(new google.maps.LatLng(position));if(point&&this.pin){this.pin.style.left=point.x+'px';this.pin.style.top=point.y+'px';}}
   onRemove(){this.pin?.remove();}
  }
  const pin=new EssenPin();pin.setMap(map);
  google.maps.event.addListenerOnce(map,'tilesloaded',()=>{canvas.classList.add('is-ready');fallback.hidden=true;});
 }
 async function load(){
  try{
   const response=await fetch('/api/map-config',{credentials:'same-origin'});
   if(!response.ok)return;
   const config=await response.json();if(!config.enabled)return;
   window.gm_authFailure=restore;
   window.essenContactMapReady=()=>{try{initialise();}catch{restore();}};
   const script=document.createElement('script');
   script.src='https://maps.googleapis.com/maps/api/js?'+new URLSearchParams({key:config.key,callback:'essenContactMapReady',loading:'async',v:'weekly'});
   script.async=true;script.onerror=restore;document.head.append(script);
  }catch{restore();}
 }
 if('IntersectionObserver' in window){const observer=new IntersectionObserver(entries=>{if(entries.some(entry=>entry.isIntersecting)){observer.disconnect();load();}},{rootMargin:'300px'});observer.observe(section);}else{load();}
})();
