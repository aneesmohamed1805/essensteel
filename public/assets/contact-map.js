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
  control('Reset',()=>{lines.forEach(line=>line.setMap(null));lines=[];map.setCenter(position);map.setZoom(15);map.setMapTypeId('roadmap');satellite.setAttribute('aria-pressed','false');});
  map.controls[google.maps.ControlPosition.TOP_LEFT].push(toolbar);
  const planner=document.createElement('form');planner.className='essen-route-planner';
  planner.innerHTML='<label for="essen-route-origin">Directions to Essen Steel</label><input id="essen-route-origin" name="origin" type="text" maxlength="240" placeholder="Enter your starting address" required autocomplete="off"><div class="essen-route-actions"><button type="submit">Show route</button><button type="button" data-locate>Use my location</button></div><p role="status" aria-live="polite"></p><a data-navigation target="_blank" rel="noopener">Start navigation in Google Maps</a>';
  section.querySelector('.contact-location-copy').append(planner);
  const input=planner.querySelector('input'),status=planner.querySelector('[role=status]'),navigation=planner.querySelector('[data-navigation]');
  const external=section.querySelector('[data-map-directions]');
  navigation.href=external.href;
  let lines=[],busy=false;
  async function plan(origin){
   if(busy)return;busy=true;planner.querySelectorAll('button').forEach(b=>b.disabled=true);status.textContent='Finding your driving route…';
   try{
    const {Route}=await google.maps.importLibrary('routes');
    const {routes}=await Route.computeRoutes({origin,destination:'places/ChIJ4RWZraL_Xj4RP_OsyJmDb2Y',travelMode:'DRIVING',routingPreference:'TRAFFIC_AWARE',fields:['path','distanceMeters','durationMillis','viewport','warnings']});
    const route=routes?.[0];if(!route?.path?.length)throw new Error('No route');
    lines.forEach(line=>line.setMap(null));
    lines=[new google.maps.Polyline({map,path:route.path,strokeColor:'#e85b08',strokeOpacity:1,strokeWeight:6})];
    const bounds=new google.maps.LatLngBounds();route.path.forEach(point=>bounds.extend(point));map.fitBounds(bounds,70);
    const mins=Math.max(1,Math.round(route.durationMillis/60000));
    status.textContent=(route.distanceMeters/1000).toFixed(1)+' km · About '+(mins>=60?Math.floor(mins/60)+' hr '+mins%60+' min':mins+' min')+' driving. Travel time may change.';
    if(route.warnings?.length)status.textContent+=' '+route.warnings.join(' ');
    const url=new URL(external.href);url.searchParams.set('origin',typeof origin==='string'?origin:origin.lat+','+origin.lng);url.searchParams.set('travelmode','driving');url.searchParams.set('dir_action','navigate');navigation.href=url.href;
   }catch{status.textContent='We couldn’t calculate this route. Try a more specific address, or continue in Google Maps.';}
   finally{busy=false;planner.querySelectorAll('button').forEach(b=>b.disabled=false);}
  }
  planner.addEventListener('submit',event=>{event.preventDefault();const origin=input.value.trim();if(origin)plan(origin);});
  planner.querySelector('[data-locate]').addEventListener('click',()=>{
   if(!navigator.geolocation){status.textContent='Location is unavailable. Enter your starting address instead.';return;}
   status.textContent='Allow location access to find your route.';
   navigator.geolocation.getCurrentPosition(location=>{input.value='My current location';plan({lat:location.coords.latitude,lng:location.coords.longitude});},()=>{status.textContent='Your location wasn’t available. Enter your starting address instead.';},{timeout:12000,maximumAge:60000});
  });
  external.addEventListener('click',event=>{event.preventDefault();planner.scrollIntoView({behavior:'smooth',block:'center'});input.focus({preventScroll:true});});
  const content=document.createElement('div');
  content.className='essen-map-info';
  const title=document.createElement('strong');title.textContent='Essen Steel Industry LLC';
  const address=document.createElement('p');address.textContent='Kizad A · Al Taweelah · Abu Dhabi, UAE';
  const directions=document.createElement('a');directions.href=section.querySelector('[data-map-directions]').href;directions.target='_blank';directions.rel='noopener';directions.textContent='Get directions';directions.addEventListener('click',event=>{event.preventDefault();external.click();});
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
