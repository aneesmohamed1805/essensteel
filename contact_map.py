"""Factory location verified in Google Maps, 7 December 2026."""
from html import escape

PLACE_ID='ChIJ4RWZraL_Xj4RP_OsyJmDb2Y'
EMBED='https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d14495.336586108773!2d54.744339249999996!3d24.7325736!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3e5effa2ad9915e1%3A0x666f8399c8acf33f!2sEssen%20Steel%20Industry%20LLC!5e0!3m2!1sen!2sae!4v1796670964527!5m2!1sen!2sae'
DIRECTIONS='https://www.google.com/maps/dir/?api=1&destination=Essen+Steel+Industry+LLC&destination_place_id='+PLACE_ID

def contact_map():
    return f'''<section class="contact-location" id="location" data-contact-map aria-labelledby="contact-location-title">
      <div class="contact-location-copy"><span class="eyebrow">Visit Essen Steel</span><h2 id="contact-location-title">Find us<br>in the Emirates.</h2><p>Our manufacturing base in Kizad.</p><address>KHIA4-18D, Kizad A<br>Al Taweelah, Abu Dhabi<br>United Arab Emirates</address><p>Contact the team before visiting to arrange your meeting.</p><div class="contact-location-actions"><a class="button" data-map-directions href="{escape(DIRECTIONS,quote=True)}" target="_blank" rel="noopener">Get directions</a><a href="tel:+97125109000">Call +971 2 510 9000</a></div></div>
      <div class="contact-location-map"><iframe title="Essen Steel factory location on Google Maps" src="{escape(EMBED,quote=True)}" width="900" height="560" style="border:0" loading="lazy" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><div class="contact-map-canvas" data-map-canvas aria-label="Interactive map of Essen Steel’s factory" hidden></div></div>
    </section><script src="/assets/contact-map.js?v=controls-1" defer></script>'''
