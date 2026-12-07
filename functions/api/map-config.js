// This is a browser Maps key, intentionally delivered to the Maps JavaScript SDK.
// Configure website AND API restrictions in Google Cloud before setting this value.
export function onRequestGet({env}) {
  const key=(env.GOOGLE_MAPS_BROWSER_KEY||'').trim();
  const enabled=/^AIza[0-9A-Za-z_-]{35}$/.test(key);
  return Response.json(enabled?{enabled:true,key}:{enabled:false},{headers:{'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});
}
