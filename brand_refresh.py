"""Evidence-led corporate story for the December 2026 review environment."""
from html import escape as e
import re

def cta(url,text,button=False):
 return f'<a class="{"button" if button else "textlink"}" href="{url}">{text}</a>'

def homepage_slider():
 slides=[
 ('Made for the work ahead','Steel wire.<br>Steel strand.','Made in the Emirates for concrete infrastructure, overhead power networks and industrial production.','sliders/opening-v1.webp','/products/','Explore products'),
 ('Made in the Emirates','Made here.<br>With purpose.','Emirati manufacturing brings product knowledge, production capability and technical collaboration together at Essen’s KEZAD base.','company/exterior-v2.webp','/about/','Meet Essen Steel'),
 ('Green manufacturing','Responsibility,<br>in the making.','Mechanical descaling, inline E-Phos and Galva Green put surface preparation and resource use within the manufacturing conversation.','company/controls-v1.webp','/sustainability/','Explore green manufacturing'),
 ('Power transmission','Strength within<br>the connection.','Steel core wire and strand reinforce ACSR overhead conductors, supporting the networks that carry electricity.','sliders/power-v1.webp','/products/acsr/','Explore steel core wire'),
 ('Industrial applications','Material for<br>what comes next.','Wire selected for cable production, spring forming and the requirements of downstream manufacturing.','sliders/manufacturing-v2.webp','/sectors/#manufacturing','Explore industrial applications'),
 ('KEZAD / Abu Dhabi','Made in the Emirates.<br>Connected to the world.','A base in the KEZAD industrial zone, close to Khalifa Port and major road networks, supports regional and international supply planning.','company/packed-v1.webp','/markets/','Explore our manufacturing base')]
 out=[]
 for i,(k,t,d,img,url,label) in enumerate(slides):
  tag='h1' if i==0 else 'h2'
  attr=f'style="--slide-image:url(\'/assets/{img}\')"' if i==0 else 'hidden'
  out.append(f'<section class="hero hero-slide hero-application brand-slide" {attr} data-slide-title="{e(k,quote=True)}" data-slide-image="{e(img,quote=True)}" aria-label="{i+1} of {len(slides)}"><div class="wrap"><span class="eyebrow">{k}</span><{tag}>{t}</{tag}><p>{d}</p>{cta(url,label,True)}</div></section>')
 controls=f'<div class="hero-controls" hidden aria-label="Slide controls"><button type="button" data-slide-step="-1" aria-label="Previous slide">←</button><span class="hero-counter" aria-hidden="true">1 / {len(slides)}</span><button type="button" data-slide-step="1" aria-label="Next slide">→</button><span class="hero-announcement" role="status"></span></div>'
 return '<div class="hero-slider" role="region" aria-roledescription="carousel" aria-label="Essen Steel: products, responsible manufacturing and global connections">'+''.join(out)+controls+'</div><script src="/assets/hero-slider.js" defer></script>'

def location_story():
 return '''<section class="wrap brand-location" id="kizad-connectivity"><div><span class="eyebrow">KEZAD industrial zone / Abu Dhabi</span><h2>Manufacturing here.<br>Reaching further.</h2><p class="ed-lead">Essen’s industrial base in Abu Dhabi connects Emirati manufacturing with regional and international supply requirements.</p></div><div class="brand-connections"><article><span>01</span><h3>Close to Khalifa Port</h3><p>Proximity to a major maritime gateway supports sea-freight planning for international orders.</p></article><article><span>02</span><h3>Connected by road</h3><p>Major road networks link the manufacturing base with destinations across the UAE and the wider GCC.</p></article><article><span>03</span><h3>Planned around your order</h3><p>Bring the destination, quantities, packaging and required documents into the supply conversation.</p></article></div><div class="brand-location-cta">'''+cta('/partnership/','Plan supply with Essen Steel')+'</div></section>'

def solar_story():
 return '''<section class="wrap brand-solar" id="solar-agreement"><div class="brand-solar-copy"><span class="eyebrow">The next step in energy sourcing</span><h2>Putting the roof<br>to work.</h2><p class="ed-lead">Essen Steel and Emerge have signed an agreement for a rooftop solar project at the manufacturing facility.</p><p>The planned system is expected to supply part of the electricity used in wire and strand production, adding on-site renewable generation to the green manufacturing approach.</p>'''+cta('/news/#emerge-solar','Read about the Emerge agreement')+'''</div><div class="brand-energy-facts"><article><strong>2.3 <small>MWp</small></strong><h3>Planned peak solar capacity</h3><p>The project’s rated generating capacity under standard test conditions.</p></article><article><strong>~8<small>%</small></strong><h3>Expected electricity contribution</h3><p>Of the facility’s total electricity requirement. Actual contribution will depend on generation and plant demand.</p></article><p class="brand-energy-status">Rooftop solar agreement with Emerge</p></div></section>'''

def replace_section(body,classes,replacement):
 return re.sub(r'<section class="'+re.escape(classes)+r'"[^>]*>[\s\S]*?</section>',lambda m:replacement,body,count=1)

def page_content(body,path):
 if path=='':
  intro='''<section class="wrap ed-home-intro"><div><span class="eyebrow">Made in the Emirates</span><h2>Made here.<br> <span>For the world ahead.</span></h2></div><div><p class="ed-lead">Wire and strand for the structures, networks and industries people depend on.</p><p>From KEZAD in Abu Dhabi, Essen brings manufacturing capability, technical collaboration and attention to the production process into every customer conversation.</p>'''+cta('/about/','Discover Essen Steel')+'</div></section>'
  body=replace_section(body,'wrap ed-home-intro',intro)
  body=body.replace('Resource Efficiency<br>in Wire Production','Responsibility,<br>in the making.')
  body=body.replace('Explore the surface treatment technologies, resource considerations and published policies behind Essen’s manufacturing approach.','Mechanical descaling and controlled surface treatment prepare the wire. Galva Green brings a chemical-free galvanising approach designed for lower environmental impact and lower heat input than conventional processing.')
  body=body.replace('Our Manufacturing','Explore green manufacturing')
  body=body.replace('lower heat input than conventional processing.</p>','lower heat input than conventional processing.</p><p class="brand-home-solar">The next step: a <strong>2.3 MWp</strong> rooftop solar agreement with Emerge, expected to meet around <strong>8%</strong> of facility electricity requirements.</p>',1)
  body=body.replace('Discuss quantities, packaging, destination and the delivery window.','Plan quantities, packaging and delivery from Essen’s KEZAD base, close to Khalifa Port and regional road networks.')
 if path=='sustainability':
  body=body.replace('Responsibility within<br>the production process.','Responsibility,<br>in the making.')
  body=body.replace('Surface preparation, process control, energy management and material handling are connected parts of wire and strand manufacture.','Green manufacturing connects surface preparation, controlled treatment, energy management and the choices behind wire and strand production.')
  body=body.replace('Essen’s published manufacturing information describes mechanical descaling and surface preparation before wire drawing.','Mechanical descaling physically removes mill scale in the prestressing wire and strand route, reducing reliance on acid treatment and the associated chemical handling, rinsing and waste streams.')
  body=body.replace('Galva Green is the galvanising technology identified in the company’s manufacturing information. The coating requirement remains specific to the product.','Essen’s Galva Green process uses a chemical-free galvanising approach designed to reduce environmental impact and operate with lower heat input than conventional processing. Coating requirements remain specific to the product.')
  marker='<section class="wrap ed-space" id="environmental-information">'
  body=body.replace(marker,solar_story()+marker,1)
 if path=='technology':
  body=body.replace('The process behind<br>the performance.','Emirati manufacturing.<br>Engineered around the material.')
  body=body.replace('Galva Green is the galvanising technology identified in Essen’s manufacturing information. Surface preparation, energy use and resource handling are part of the production story.','Mechanical preparation, inline E-Phos treatment and Galva Green galvanising connect the production route with resource use and product requirements.')
  body=body.replace('Explore the approach alongside the published Energy and EHS policies.','Explore the processes, ISO 50001 energy management and the planned 2.3 MWp rooftop solar project with Emerge.')
 if path=='about':
  marker='<section class="wrap cp-market-story"'
  body=body.replace(marker,location_story()+marker,1)
 if path=='markets':
  body=body.replace('An industrial base in Kizad, close to Khalifa Port, connects the manufacturing conversation with domestic and international supply requirements.','From the KEZAD industrial zone in Abu Dhabi, proximity to Khalifa Port and major road networks supports access to regional and international markets.')
  body=body.replace('<div id="markets">',location_story()+'<div id="markets">',1)
 if path=='partnership':
  body=body.replace('Essen’s Kizad location supports domestic and international supply discussions. Give the destination and documentation requirements when enquiring.','Essen’s base in the KEZAD industrial zone is close to Khalifa Port and major UAE road networks. Connect that location advantage with your destination, packaging, documentation and requested delivery programme.')
 if path=='news':
  marker='<section class="wrap'
  # Place the announcement after the existing hero, before the news cards.
  end=body.find('</section>')
  feature='''<section class="wrap brand-news" id="emerge-solar"><div><span class="eyebrow">Energy / Company news</span><h2>Essen Steel and Emerge sign<br>a rooftop solar agreement.</h2><p class="ed-lead">A 2.3 MWp project, expected to meet around 8% of the facility’s total electricity requirement.</p><p>The agreement, signed at ADIPEC, brings a planned source of renewable electricity into Essen’s manufacturing story. Emerge is a joint venture between Masdar and EDF power solutions.</p>'''+cta('/sustainability/#solar-agreement','Explore the solar project')+'''</div><div class="brand-news-mark"><span>Made in the Emirates</span><strong>Energy for<br>the work ahead.</strong><p>Rooftop solar agreement with Emerge</p></div></section>'''
  if end>=0:body=body[:end+10]+feature+body[end+10:]
 return body

def metadata(path,title,description):
 values={
 '':('Steel Wire & Strand | Made in the Emirates','Steel wire and strand made in the Emirates. Explore Essen Steel products, green manufacturing and supply from KEZAD, Abu Dhabi.'),
 'sustainability':('Green Manufacturing | Processes, Energy and Solar','Explore Essen Steel mechanical descaling, E-Phos, Galva Green, ISO 50001 energy management and the planned Emerge rooftop solar project.'),
 'markets':('Made in the Emirates, Connected to the World','Explore Essen Steel’s manufacturing base in the KEZAD industrial zone, proximity to Khalifa Port and road links supporting regional and international supply.'),
 'news':('Company News and Technical Insights','Follow Essen Steel company news, including the Emerge rooftop solar agreement, and explore practical material and manufacturing insights.')}
 return values.get(path,(title,description))
