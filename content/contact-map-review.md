# Contact-page Google Map

Environment: review branch / Cloudflare Pages staging. Date: 7 December 2026.

The public Google Maps factory listing was verified by business name, telephone 02 510 9000 and the linked essensteel.com website. The staff camp is a different listing and is not used.

- Factory coordinates: 24.7463347, 54.752866
- Place ID: ChIJ4RWZraL_Xj4RP_OsyJmDb2Y
- Listing: https://www.google.com/maps/search/?api=1&query=Essen+Steel+Industry+LLC&query_place_id=ChIJ4RWZraL_Xj4RP_OsyJmDb2Y
- Google Cloud project created: Essen Steel Website / profound-nuance-517019-q2
- Official embed copied from Google Maps Share / Embed a map.

The contact form and contact details are preserved. A responsive location section adds a charcoal information panel, orange directions CTA and official interactive Google embed. Google branding, attribution and controls remain intact; the iframe is not recoloured with CSS filters or obscured with overlays.

Prepared custom map mode uses Google Maps JavaScript, a neutral grey/warm orange road palette and a marker containing the actual Essen logo. No invented map imagery. The custom marker is an OverlayView; no deprecated legacy Marker object is used. Cooperative gestures prevent scroll trapping, keyboard controls remain enabled and street-view controls are suppressed. Google SDK loading is lazy and asynchronous.

Activation requires a dedicated Google Maps browser key in Cloudflare Pages GOOGLE_MAPS_BROWSER_KEY. It must be restricted to the Maps JavaScript API and the exact authorised review/production website origins. The endpoint intentionally returns only this browser credential to the SDK; no server-only or unrelated secret is returned. An unconfigured key, script failure or authentication failure retains the official embedded map. Map coordinates and directions do not require user geolocation.

Implemented: dedicated Maps JavaScript key restricted to the review and Essen production origins, encrypted Cloudflare environment variable, 30 dynamic map loads/day and zero unused 3D/grounding loads. US$10 monthly project-only budget alerts at 50%, 90% and 100%; these are alerts, not a monetary hard cap. Custom mode and factory marker verified on staging. Wein configuration unchanged.

Added explicit zoom in/out, live traffic toggle, satellite toggle and reset-to-factory controls. Directions uses Google Maps with the factory destination and no fixed origin, allowing Google Maps to use the visitor’s current location or a chosen starting point. No extra routing API or site geolocation permission is required. Fullscreen remains available. Contact form and surrounding layout preserved.

In-map driving routes: Routes API enabled for the dedicated Essen project; website key now allows only Maps JavaScript API and Routes API. ComputeRoutes daily quota set to 5 and verified in Cloud Console. Manual starting address or explicit user-triggered geolocation; no automatic location request, storage or server logging. Route path, distance, traffic-aware estimated driving time and provider warnings render in the branded map. External navigation remains available when routing fails or quota is exhausted. No Wein changes.
