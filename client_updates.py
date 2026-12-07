"""Reconcile the supplied brand and technical inputs with the review edition."""
from pathlib import Path
from html import escape as e
import json,re
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.parse import quote
from redesign import hero,heading,label,action,picture,endnote
from tile_imagery import tile_asset,tile_alt

HERE=Path(__file__).parent
SUPPLIED=json.loads((HERE/'content/client-documents.json').read_text())
LEGACY=json.loads((HERE/'content/recovered-assets.json').read_text())['documents']
DOCUMENTS=[next(x for x in LEGACY if x['id']=='company-brochure')]+[x for x in SUPPLIED if x['category']=='brochures']+[x for x in SUPPLIED if x['category']!='brochures']+[x for x in LEGACY if x['category']=='policies']
CATEGORIES=[('brochures','Brochures'),('management-certificates','Management systems'),('product-certificates','Product conformity'),('authority-economic','Authority & ICV records'),('environmental','Environmental information'),('policies','Policies')]
BROCHURES={x['id']:x for x in DOCUMENTS if x['category']=='brochures'}
LINKEDIN='https://www.linkedin.com/company/essen-steel/'
VALUES=[('Accountability','We own every commitment.'),('Reliability','Consistency in quality and delivery.'),('Responsibility','Sustainable, ethical manufacturing.'),('Collaboration','We work with customers, not just for them.'),('Excellence','Best technology. Best product. Best discipline.'),('Integrity','Transparent materials, honest communication.'),('Growth','Continuous innovation and expansion.')]
PRODUCTS=[
 ('pc','LRPC Strand','Concrete reinforcement','Low-relaxation seven-wire steel strand for prestressed concrete. The strand introduces compression into the concrete as part of the designed structural system.','lrpc-brochure','essen/strand-production'),
 ('pc-wire','PC Wire','Concrete reinforcement','Steel wire for prestressed concrete reinforcement. PC wire and seven-wire PC strand are distinct products; match the construction to the design specification.','pc-wire-brochure','essen/pc-wire-coils'),
 ('acsr','ACSR Steel Core Wire & Strand','Energy & cable systems','Steel core wire and strand for reinforcement within ACSR overhead conductors. Essen supplies the steel core component, rather than the complete aluminium conductor.','acsr-brochure','essen/acsr-reel'),
 ('as-wire','Aluminium-Clad Steel Wire','Energy & cable systems','AS wire combines a steel core with an aluminium cladding layer. The supplied literature covers conductor cores, ground wire and OPGW-related wire applications.','as-wire-brochure','essen/as-wire-section'),
 ('cable-armouring','Cable Armouring Galvanised Wire','Energy & cable systems','Galvanised steel wire for the armouring layer of a cable. Specify the mechanical properties, coating and cable-manufacturing requirements.','cable-armouring-brochure','essen/cable-wire-stock'),
 ('submarine-armouring','Submarine Cable Armouring Wire','Energy & cable systems','Steel armouring wire supplied to cable manufacturers for submarine cable constructions. Essen’s material is a component of the finished cable system.','submarine-brochure','essen/wire-dispatch'),
 ('galv','Hot-Dip Galvanised Steel Wire','Engineering & industry','Zinc-coated steel wire for industrial processing, fencing and agricultural applications. Coating class and mechanical properties are selected for the end use.','galvanised-brochure','essen/galvanised-coils'),
 ('cold-drawn','Cold Drawn Steel Wire','Engineering & industry','Steel wire drawn to the required size for downstream manufacture. The supplied literature distinguishes cold drawn and spring wire grades and their applications.','cold-drawn-brochure','essen/cold-drawn-coil'),
 ('spring','Mattress Spring Wire','Engineering & industry','Steel wire formed by bedding manufacturers into spring components. Confirm the wire grade, dimensions and pack arrangement for the spring-forming process.','cold-drawn-brochure','essen/spring-forms'),
 ('duct','Duct Wire','Engineering & industry','Steel wire for duct and cable-installation requirements. Describe the intended function, dimensions, handling and pack requirements in the enquiry.','company-brochure','essen/drawn-wire-pack'),
 ('special','Specialist Wires','Engineering & industry','Wire for downstream forming, nail manufacture, binding and other specified industrial uses. Discuss the finished application and required wire properties.','cold-drawn-brochure','essen/wire-takeup-detail')]
PROFILE_IMAGES={
 'pc':('company/strand-v2','Prestressing strand at Essen Steel'),
 'pc-wire':('product-details/pc-wire-detail-v1','Prestressing wire coils'),
 'acsr':('product-details/acsr-detail-v1','Steel core wire on a wooden drum'),
 'as-wire':('essen/as-wire-section','Aluminium-clad steel wire section views'),
 'cable-armouring':('essen/cable-wire-stock','Steel wire coils on carriers'),
 'submarine-armouring':('essen/wire-dispatch','Steel wire coils prepared for handling'),
 'galv':('product-details/galv-detail-v1','Galvanised steel wire coils'),
 'cold-drawn':('tiles/cold-drawn-v1','Cold drawn wire packing'),
 'spring':('product-details/spring-assembly-v1','Mattress spring assemblies'),
 'duct':('product-details/duct-detail-v1','Packed steel wire'),
 'special':('product-details/wire-takeup-v1','Wire take-up and packing'),
}

PROFILES={
 'pc': [('Construction','Seven-wire, low-relaxation prestressing strand'),('Literature coverage','ASTM, BS and other listed national standard tables'),('Selection factors','Nominal diameter, tensile grade, relaxation class and packing')],
 'pc-wire':[('Material form','Prestressing wire, distinct from seven-wire strand'),('Literature references','ASTM A421/A421M and BS 5896 are listed'),('Selection factors','Wire designation, surface finish, relaxation and coil arrangement')],
 'acsr':[('Available forms in the literature','Single wire, seven-wire strand and nineteen-wire strand'),('Literature references','IEC 60888, BS EN 50189 and ASTM B498/B498M are listed'),('Selection factors','Core construction, wire grade, coating and finished conductor design')],
 'as-wire':[('Construction','Steel core with a bonded aluminium cladding layer'),('Process described','Continuous extrusion bonds aluminium to the steel wire'),('Applications in the literature','Conductor core, ground wire, guy wire and OPGW-related wire')],
 'cable-armouring':[('Role','Wire within the armouring layer of the cable'),('Properties to confirm','Diameter, tensile strength, elongation and zinc coating'),('Supply arrangement','Coil dimensions, pack weight and marking to match the cable line')],
 'submarine-armouring':[('Role','Steel armouring material for submarine cable construction'),('Literature coverage','Submarine and terrain cable wire classes are shown separately'),('Properties to confirm','Mechanical properties, coating, wire diameter and coil arrangement')],
 'galv':[('Finish','Hot-dip zinc coating on steel wire'),('Literature coverage','Commercial and heavy galvanising; soft, hard and high-tensile classes'),('Applications','Industrial processing, fencing, mesh, binding and agriculture')],
 'cold-drawn':[('Material form','Steel wire reduced through a drawing process'),('Literature coverage','Separate cold drawn and spring wire profiles'),('Selection factors','Material grade, diameter, mechanical properties, finish and pack format')],
 'spring':[('Downstream process','Spring forming for bedding and general engineering'),('Literature reference','EN 10270-1 spring-wire information is included'),('Selection factors','Spring design, wire class, diameter and feeding arrangement')],
 'duct':[('Intended use','Duct and cable-installation requirements'),('Details to provide','Installation method, wire dimensions and handling requirements'),('Documentation','Request the current product-specific data for your requirement')],
 'special':[('Application-led selection','Nail manufacture, binding, forming and other industrial requirements'),('Details to provide','Finished component, forming operation, coating and mechanical properties'),('Technical route','Confirm the relevant product and literature with the technical team')]
}
PHOTO_REPLACEMENTS={
 'catalogue-pc':'essen/strand-production','slot-use-0':'essen/drawing-factory','slot-article-1':'essen/process-monitoring',
 'catalogue-acsr':'essen/acsr-reel','slot-applications-1':'essen/acsr-core','slot-products-0':'essen/cable-wire-stock',
 'catalogue-galv':'essen/galvanised-coils','slot-coils-1':'essen/wire-takeup','slot-coils-0':'essen/wire-takeup-detail',
 'catalogue-spring':'essen/spring-forms','slot-coils-3':'essen/drawn-wire-pack','slot-products-1':'essen/cold-drawn-coil',
 'catalogue-duct':'essen/cable-wire-stock','slot-details-2':'essen/drawn-wire-pack','slot-context-3':'essen/wire-dispatch',
 'catalogue-special':'essen/wire-takeup','slot-wire-1':'essen/digital-control','slot-wire-0':'essen/wire-takeup-detail',
 'slot-matching-2':'essen/strand-production','slot-core-0':'essen/acsr-reel','slot-products-3':'essen/galvanised-coils','slot-coils-2':'essen/spring-forms','slot-products-2':'essen/cable-wire-stock','slot-wire-2':'essen/cold-drawn-coil',
 'home-infra':'essen/strand-coil','home-power':'essen/acsr-core','home-bedding':'essen/drawn-wire-pack',
 'slot-civil-0':'essen/strand-packing','slot-core-1':'essen/acsr-core','slot-applications-2':'essen/galvanised-coils','slot-applications-3':'essen/spring-forms','slot-context-2':'essen/cable-wire-stock','slot-details-1':'essen/digital-control',
 'sector-infrastructure':'essen/strand-production','slot-process-0':'essen/strand-coil','construction':'essen/pc-wire-coils','power':'essen/acsr-reel','duct':'essen/cable-wire-stock','galv':'essen/galvanised-coils','special':'essen/wire-takeup','bedding':'essen/spring-forms',
 'slot-supply-0':'essen/wire-dispatch','slot-use-2':'essen/digital-control','slot-supply-1':'essen/strand-stock',
 'slot-civil-2':'essen/strand-production','slot-applications-0':'essen/drawing-factory','slot-article-3':'essen/process-monitoring',
 'slot-engineering-2':'essen/digital-control','slot-article-0':'essen/strand-production','slot-quality-2':'original/standards-testing-facility-thumb-c',
 'contact-editorial':'essen/galvanising-factory','slot-matching-0':'essen/wire-dispatch','original/about-vision-thumb':'essen/galvanising-hall',
 'green-overview':'original/technology-green-side-thumb','green-home':'essen/galvanising-hall',
 'hero-real-opening':'essen/galvanising-factory','hero-real-infra':'essen/strand-production','hero-real-construction':'essen/pc-wire-coils','hero-real-manufacturing':'essen/drawing-factory','hero-power':'essen/acsr-core','hero-telecommunications':'essen/cable-wire-stock','hero-other':'essen/galvanised-coils','hero-bedding':'essen/spring-forms',
 'insights/home-pc-strand':'essen/strand-packing','insights/index-pc-strand':'essen/strand-production','insights/home-mill-test-report':'original/standards-testing-facility-thumb-b','insights/index-mill-test-report':'original/standards-testing-facility-thumb-b'}

def catalogue_card(d):
    brochure=d['category']=='brochures'
    id=d['id'];url='/brochures/'+id+'/' if brochure else '/documents/'+id+'.pdf'
    title=d['title'];date=d.get('valid_until');status=d.get('status','Published edition')
    if date and date<datetime.now(ZoneInfo('Asia/Dubai')).date().isoformat():status='Renewal required'
    note=d.get('note','');scope=d.get('scope','')
    if d['category']=='environmental':
        status='Verification statement'
        note='Dated 30 December 2024, with stated validity until 29 December 2029 if the production system is unchanged. Read with the corresponding complete EPD and life-cycle assessment calculations, as required by the statement.'
    if id=='company-brochure':
        title='Company Brochure';scope='40 pages · company and product range';note='Company profile and product range. Confirm current technical information and documents for your enquiry.'
    cta='Register to download' if brochure else 'Download PDF'
    preview='Explore brochure' if brochure else 'View PDF ↗'
    target='' if brochure else ' target="_blank" rel="noopener"'
    extra='' if brochure else ' download'
    return f'''<article class="ed-document" data-document data-category="{d['category']}"><a class="ed-document-preview" href="{url}"{target} aria-label="{e(preview+' '+title,quote=True)}">{picture('documents/'+id,title+' document preview')}<span>{preview}</span></a><div class="ed-document-copy"><span class="ed-status {'ed-status-archive' if status=='Renewal required' else ''}">{e(status)}</span><h3>{e(title)}</h3><p class="ed-document-scope">{e(scope)}</p><p class="ed-document-note">{e(note)}</p><a class="textlink" href="{url}"{extra}>{cta} <span aria-hidden="true">{'→' if brochure else '↓'}</span></a></div></article>'''

def collection(category,docs=None):
    docs=DOCUMENTS if docs is None else docs
    return '<div class="ed-document-grid">'+''.join(catalogue_card(d) for d in docs if d['category']==category)+'</div>'

def filters(docs):
    cats=[(id,title) for id,title in CATEGORIES if any(d['category']==id for d in docs)]
    return f'<div class="ed-library-tools"><label for="document-search">Find a document<input id="document-search" type="search" placeholder="Search a product, standard or policy…"></label><div class="ed-filter-list" role="group" aria-label="Document categories"><button type="button" data-document-filter="all" aria-pressed="true">All documents <span>{len(docs)}</span></button>'+''.join(f'<button type="button" data-document-filter="{id}" aria-pressed="false">{title}</button>' for id,title in cats)+f'</div><p class="ed-filter-result" role="status">{len(docs)} documents</p></div>'

def library(docs):
    content='<section class="wrap ed-library">'+filters(docs)
    for id,title in CATEGORIES:
        if not any(d['category']==id for d in docs):continue
        desc={'brochures':'Browse the product literature and register with your business details to download.','management-certificates':'Management-system documents have a defined facility and manufacturing scope. Read the stated validity and conditions.','product-certificates':'Product conformity, approval and licensing documents. Standards, construction and dimensions remain specific to each scope.','authority-economic':'Authority registrations, supplier prequalification and economic contribution records are different types of evidence.','environmental':'Product-specific verification statements. Read these alongside the corresponding EPD and life-cycle assessment calculations.','policies':'The published Quality, EHS and Energy policy documents.'}[id]
        content+=f'<section class="ed-doc-section" id="{id}" data-document-section>{heading("Document collection",title,desc)}'+collection(id,docs)+'</section>'
    return content+'<p id="document-empty" hidden>No matching documents. Try another product, standard or policy.</p></section><script src="/assets/documents.js" defer></script>'

def map_block(projects=False):
    svg=(HERE/'public/assets/world-map.svg').read_text()
    title='Made in the Emirates.<br>For your project.' if projects else 'A UAE manufacturing base.<br>An international outlook.'
    text='Wire and strand manufactured in the UAE. Share your project location, material specification and programme with the technical team.' if projects else 'Explore the markets identified in the company’s literature and bring your destination, specification and documentation requirements into the supply discussion.'
    buttons=[('GCC','UAE & GCC'),('Asia','Asia'),('Europe','Europe & UK'),('Africa','Africa'),('North America','North America'),('Oceania','Australia')]
    return f'<section class="wrap cp-map" data-market-map>{heading("Project enquiries" if projects else "International markets",title,text)}<div class="cp-map-controls" role="group" aria-label="Explore market regions">'+''.join(f'<button type="button" data-region="{id}" aria-pressed="false">{name}</button>' for id,name in buttons)+f'</div><div class="cp-map-art">{svg}</div><p class="cp-map-caption" role="status">Manufacturing base: Kizad, Abu Dhabi, UAE.</p><p class="cp-map-note">The map identifies geographical regions and Essen’s manufacturing base; it does not plot individual project sites.</p>{action("/contact/#quote","Discuss your destination")}</section><script src="/assets/markets.js" defer></script>'

def collaboration():
    roles=[('Engineering ↔ Engineering','Application, design standard, dimensional needs and technical challenges.'),('Quality ↔ Quality','Test methods, acceptance criteria, traceability and documentation.'),('Production ↔ Production','Forming behaviour, feeding, coil arrangement and handling constraints.'),('Sales & logistics ↔ Procurement & receiving','Quantities, commercial requirements, delivery windows and receipt arrangements.')]
    return '<section class="wrap cp-collaboration" id="collaboration">'+heading('Cross-functional collaboration','Connect the right people.<br>Resolve the technical detail.','Essen’s collaborative model connects the relevant departments with their counterparts in the client’s organisation. Technical requirements and available solutions are discussed across disciplines, rather than passed through a single sales conversation.')+'<div class="cp-role-grid">'+''.join(f'<article><h3>{t}</h3><p>{d}</p></article>' for t,d in roles)+'</div>'+action('/partnership/','Explore partnership & supply')+'</section>'

def values():
    return '<section class="wrap cp-values" id="values">'+heading('Our core values','The principles<br>behind the partnership.')+'<div>'+''.join(f'<article><span>0{i}</span><h3>{name}</h3><p>{desc}</p></article>' for i,(name,desc) in enumerate(VALUES,1))+'</div></section>'

def main_navigation():
    groups=[
      ('Corporate','A UAE manufacturer.<br>A collaborative partner.','Explore the company’s purpose, values, markets and approach to working with customers.','/about/','About Essen Steel', [('About','/about/'),('Vision & Mission','/about/#purpose'),('Core Values','/about/#values'),('Markets','/markets/'),('Partnership & Supply','/partnership/'),('Policies','/policies/')], [('original/about-plant-thumb','The company','/about/','Made in the Emirates.'),('essen/digital-control','Cross-functional collaboration','/innovation/#collaboration','Connect the technical teams around the requirement.')]),
      ('Products','Wire and strand.<br>By application.','Explore concrete reinforcement, energy and cable materials, and wire for industrial processing.','/products/','Explore all products',[(name,'/products/'+slug+'/') for slug,name,*_ in PRODUCTS],[('documents/lrpc-brochure','Product literature','/downloads/#brochures','Register to download the product brochures.'),('essen/cable-wire-stock','International markets','/products/#markets','Plan for the destination and receiving process.')]),
      ('Applications','The material within<br>the wider system.','Understand the role of Essen’s wire or strand in the structure, conductor or downstream process.','/sectors/','Explore applications',[(t,'/sectors/#'+s) for s,t in [('infra','Infrastructure'),('construction','Construction'),('power','Power Transmission'),('telecommunications','Telecommunications'),('other','Agriculture & Fencing'),('manufacturing','Manufacturing'),('bedding','Bedding')]],[('essen/strand-production','Concrete reinforcement','/products/pc/','Low-relaxation strand for prestressed concrete.'),('essen/acsr-core','Conductor core material','/products/acsr/','Steel core wire and strand for ACSR.')]),
      ('Manufacturing','The process.<br>The evidence.','Explore production technology, quality controls and the documents behind the material.','/technology/','Manufacturing overview',[('Overview','/technology/'),('Green Manufacturing','/sustainability/'),('Quality & Testing','/standards/'),('Certifications','/certifications/'),('Document Centre','/downloads/'),('Brochures','/downloads/#brochures')],[('essen/drawing-factory','Manufacturing technology','/technology/','Follow the wire through the production route.'),('documents/iso-50001','Certification documents','/certifications/','Read the scope, issuing body and stated validity.')]),
      ('Innovation','Better questions.<br>Shared solutions.','Technical development begins with understanding what the material needs to do in the client’s process.','/innovation/','Explore innovation',[('Technical Collaboration','/innovation/#collaboration'),('Product Development','/innovation/#development'),('Process Technology','/technology/'),('Environmental Information','/certifications/#environmental')],[('essen/process-monitoring','Process understanding','/innovation/','Connect product behaviour with manufacturing controls.'),('essen/galvanising-factory','Responsible technology','/sustainability/','Explore the process and its supporting evidence.')]),
      ('Projects','Start with the<br>project requirement.','Connect the application, material specification and delivery programme.','/projects/','Explore projects',[('Project Enquiries','/projects/'),('Global Map','/projects/#markets'),('Applications','/sectors/'),('LRPC Strand','/products/pc/')],[('essen/strand-coil','Prestressing requirements','/products/pc/','Discuss strand construction, grade and evidence.'),('essen/wire-dispatch','Planning supply','/partnership/','Consider packing, handling and staged receipt.')]),
      ('News & Insights','Knowledge.<br>Company updates.','Technical reading, company news and ways to connect with the Essen team.','/news/','News & insights',[('Company News','/news/'),('Events','/events/'),('Insights','/insights/'),('LinkedIn',LINKEDIN)],[('essen/strand-production','Understanding PC Strand','/insights/pc-strand/','How the strand works in concrete construction.'),('essen/process-monitoring','Mill Test Reports','/insights/mill-test-report/','Connect the material identifier with its results.')])]
    menu_images={
      'Corporate':['company/exterior-v2','company/meeting-v1'],
      'Products':['documents/lrpc-brochure','refresh/markets-v1'],
      'Applications':['polish/bridge-infra-v1','sliders/power-v1'],
      'Manufacturing':['company/hall-v2','documents/iso-50001'],
      'Innovation':['company/production-v2','company/green-v2'],
      'Projects':['polish/bridge-pc-v1','company/stock-v2'],
      'News & Insights':['company/strand-v2','polish/documentation-v1'],
    }
    out=''
    for title,h,desc,url,cta,links,cards in groups:
        cards=[(menu_images[title][i],t,u,d) for i,(_,t,u,d) in enumerate(cards)]
        out+=f'<details class="mega-menu"><summary>{title}<span class="mega-chevron" aria-hidden="true"></span></summary><div class="mega-panel"><div class="mega-grid"><div class="mega-intro">{label(title)}<h2>{h}</h2><p>{desc}</p>{action(url,cta,True)}</div><ul class="mega-links">'+''.join(f'<li><a href="{u}">{e(t)}<span aria-hidden="true">↗</span></a></li>' for t,u in links)+'</ul>'
        out+=''.join(f'<a class="mega-card" href="{u}">{picture(img,"",eager=False)}<h3>{t}</h3><p>{d}</p><span class="textlink">Explore →</span></a>' for img,t,u,d in cards)
        out+=f'<div class="mega-aside">{label("Talk to Essen Steel")}<h3>Bring the requirement.</h3><p>Share the application, product specification and documents your project needs.</p>{action("/contact/#quote","Discuss your specification")}</div></div></div></details>'
    return out+'<a href="/contact/">Contact</a>'

def finalise_page(body,path=''):
    # Align older page imagery with the authentic material supplied this turn.
    for old,new in PHOTO_REPLACEMENTS.items():body=body.replace('/assets/'+old+'.webp','/assets/'+new+'.webp')
    body=re.sub(r'data-slide-image="([^"]+)\.webp"',lambda m:'data-slide-image="'+PHOTO_REPLACEMENTS.get(m[1],m[1])+'.webp"',body)
    descriptions={
      'strand-production':'Steel prestressing strand within Essen Steel’s production facility',
      'drawing-factory':'Wire drawing equipment in Essen Steel’s factory',
      'process-monitoring':'Thermal process monitoring on Essen Steel manufacturing equipment',
      'strand-coil':'A finished prestressing strand coil shown in Essen Steel’s literature',
      'strand-packing':'Wrapped strand coils in Essen Steel’s manufacturing facility',
      'strand-stock':'Packed steel strand coils in the factory stock area',
      'acsr-reel':'Steel core wire wound onto a reel',
      'acsr-core':'Steel core wire on a wooden reel',
      'cable-wire-stock':'Cable armouring wire coils on factory carriers',
      'as-wire-section':'Aluminium-clad steel wire cross-sections shown in Essen’s AS Wire brochure',
      'galvanising-factory':'Wire processing equipment in Essen Steel’s factory',
      'galvanising-hall':'Essen Steel’s wire processing and galvanising hall',
      'wire-takeup':'Steel wire on a take-up reel in the manufacturing line',
      'wire-takeup-detail':'Wire take-up equipment and a reel of finished wire',
      'galvanised-coils':'Galvanised steel wire coils manufactured by Essen Steel',
      'digital-control':'Process controls shown in Essen Steel’s manufacturing literature',
      'wire-dispatch':'Wire coils secured in the factory dispatch area',
      'cold-drawn-coil':'A coil of cold drawn steel wire',
      'drawn-wire-pack':'Packed drawn steel wire on a coil former',
      'spring-forms':'Spring wire forms shown in Essen’s cold drawn wire literature',
      'pc-wire-coils':'Coiled prestressing wire shown in Essen’s PC Wire brochure'}
    def authentic_alt(m):
        tag=m[0];found=re.search(r'/assets/essen/([a-z0-9-]+)\.webp',tag)
        if found and found[1] in descriptions:
            tag=re.sub(r'alt="[^"]*"','alt="'+e(descriptions[found[1]],quote=True)+'"',tag)
        elif '/assets/original/standards-testing-facility-' in tag:
            tag=re.sub(r'alt="[^"]*"','alt="Testing equipment in Essen Steel’s laboratory"',tag)
        return tag
    body=re.sub(r'<img\b[^>]*>',authentic_alt,body)
    for d in BROCHURES.values():
        body=body.replace('href="/documents/'+d['id']+'.pdf"','href="/brochures/'+d['id']+'/"')
    def clean_anchor(m):
        tag=m.group()
        if 'href="/brochures/' in tag:tag=tag.replace(' download','').replace(' target="_blank"','')
        return tag
    body=re.sub(r'<a\b[^>]*>',clean_anchor,body)
    body=body.replace('Find out more','Discuss your requirements')
    # Keep provenance in the review register; public language speaks as Essen.
    for before,after in {
      'Client-supplied product literature.':'Product literature.',
      'Supplied edition':'Published edition',
      'the supplied product literature':'the product literature',
      'The supplied product literature':'The product literature',
      'The supplied literature':'The product literature',
      'the supplied literature':'the product literature',
      'Essen’s workshop and strategy describe product development in collaboration with customers.':'Essen’s collaborative approach brings product development into the customer conversation.',
      'the supplied documents':'the documents',
      'This supplied edition has expired':'This edition has expired',
      'Supplied licence expired':'This licence expired',
      'The supplied ICIS statements':'The ICIS verification statements',
      'Those supporting calculations have not yet been supplied. The statements do not, by themselves, establish a low carbon footprint or a comparison with another product.':'Request the complete EPD and calculations to assess the result, declared unit and life-cycle scope. The statements alone do not establish a comparative carbon footprint.',
      'which have not been supplied.':'required to assess the full product result.',
      'Low carbon footprints':'Low Carbon Footprints',
      'The map identifies geographical regions and Essen’s manufacturing base; it does not plot individual project sites.':'Essen’s manufacturing base and geographical market regions.',
      'The supplied ISO 50001:2018 certificate':'The ISO 50001:2018 certificate',
      'The supplied licence expired':'The licence edition expired'
    }.items():body=body.replace(before,after)
    body=re.sub(r'Reduced [Cc]arbon [Ff]ootprints?','Low carbon footprints',body,flags=re.I)
    refresh = {
      'about': [('original/about-plant-thumb','refresh/about-stock-v1','Steel wire stock arranged within Essen’s factory')],
      'technology': [('original/technology-green-side-thumb','refresh/green-process-v1','Steel wire processing stations and safety guards at Essen Steel')],
      'sustainability': [('original/technology-green-side-thumb','refresh/green-process-v1','Steel wire processing stations and safety guards at Essen Steel')],
      'partnership': [('essen/wire-dispatch','refresh/dispatch-v1','Wrapped strand stock prepared for handling and delivery')],
      'markets': [('essen/wire-dispatch','refresh/markets-v1','Container port logistics supporting international supply')],
      'projects': [('essen/strand-coil','refresh/projects-v1','Architectural context based on Downtown Views II')],
      'innovation': [('essen/process-monitoring','company/production-v2','Wire take-up stations and coils at Essen Steel')],
      'sectors': [('essen/strand-production','sliders/rail-v2','A freight train crossing a concrete railway viaduct in the UAE')],
      'insights/pc-strand': [('essen/strand-production','company/strand-v2','Prestressing strand in the manufacturing environment')],
      'insights/mill-test-report': [('original/standards-testing-facility-thumb-c','polish/documentation-v1','Inspection paperwork with steel wire and measurement tools')],

    }
    for old,new,alt in refresh.get(path,[]):
        body=re.sub(r'<img\b[^>]*src="/assets/'+re.escape(old)+r'\.webp"[^>]*>',lambda m:re.sub(r'alt="[^"]*"','alt="'+e(alt,quote=True)+'"',m[0].replace('/assets/'+old+'.webp','/assets/'+new+'.webp')),body)
    if path=='contact':
        from contact_map import contact_map
        body=body.replace('<div class="catalogue-guide">',contact_map()+'<div class="catalogue-guide">',1)
    # Company scenes use real photographs supplied in the December image folder.
    company = {
      'about':[('refresh/about-stock-v1','company/exterior-v2','Essen Steel factory exterior and entrance')],
      'technology':[('original/technology-e-phos-thumb-a','company/hall-v2','Production equipment and clear aisles inside Essen Steel'),('refresh/green-process-v1','company/green-v2','Surface-treatment equipment within Essen Steel’s factory'),('original/technology-e-phos-thumb-b','company/controls-v1','Inline process equipment and controls at Essen Steel'),('original/technology-low-relaxation-line-thumb','company/low-relaxation-v1','Reel equipment shown in Essen Steel’s low-relaxation line'),('original/technology-safety-first-thumb','company/guards-v1','Guarded manufacturing equipment at Essen Steel')],
      'sustainability':[('refresh/green-process-v1','company/green-v2','Surface-treatment equipment within Essen Steel’s factory'),('essen/galvanising-hall','company/hall-v2','Essen Steel manufacturing hall')],
      'partnership':[('refresh/dispatch-v1','company/packed-v1','Wrapped strand coils prepared for delivery'),('essen/digital-control','company/meeting-v1','A technical meeting at Essen Steel'),('essen/strand-stock','company/stock-v2','Wire stock arranged inside Essen Steel')],
      'contact':[('essen/wire-dispatch','company/exterior-v2','Essen Steel factory and office entrance')],
      'innovation':[('essen/digital-control','company/meeting-v1','A cross-functional meeting at Essen Steel')],
      'standards':[('original/standards-testing-facility-thumb-a','company/laboratory-v2','Testing apparatus in Essen Steel’s laboratory'),('original/standards-testing-facility-thumb-b','company/specimen-v1','Steel strand specimens prepared for laboratory testing')],
      'events':[('essen/drawing-factory','company/meeting-v1','A meeting with the Essen Steel team')],
      'news':[('essen/digital-control','company/exterior-v2','Essen Steel factory exterior'),('essen/strand-production','company/strand-v2','Prestressing strand in the manufacturing environment'),('original/standards-testing-facility-thumb-b','polish/documentation-v1','Inspection paperwork and measurement tools')],
      'insights':[('essen/strand-production','company/strand-v2','Prestressing strand in the manufacturing environment'),('original/standards-testing-facility-thumb-b','polish/documentation-v1','Inspection paperwork and measurement tools')],
      '':[('essen/strand-packing','company/strand-v2','Prestressing strand in the manufacturing environment'),('original/standards-testing-facility-thumb-b','polish/documentation-v1','Inspection paperwork and measurement tools')],
    }
    for old,new,alt in company.get(path,[]):
        body=re.sub(r'<img\b[^>]*src="/assets/'+re.escape(old)+r'\.webp"[^>]*>',lambda m:re.sub(r'alt="[^"]*"','alt="'+e(alt,quote=True)+'"',m[0].replace('/assets/'+old+'.webp','/assets/'+new+'.webp')),body)
    return body

def strip_link_arrows(html):
    arrows=re.compile(r'[←→↑↓↗↘↙↖⇒➜➝⟶]|&(?:rarr|larr|uarr|darr|nearr|searr|swarr|nwarr);')
    def clean(m):
        tag=m[0]
        if tag.startswith('<button') and ('data-slide-step' in tag or 'aria-label="Previous' in tag or 'aria-label="Next' in tag):return tag
        tag=arrows.sub('',tag)
        tag=re.sub(r'<span\b[^>]*>\s*</span>','',tag)
        tag=re.sub(r'\s+</a>','</a>',tag)
        return tag
    return re.sub(r'<a\b[^>]*>[\s\S]*?</a>|<button\b[^>]*>[\s\S]*?</button>',clean,html)

def rebuild(ctx):
    def page(path,title,description,content):ctx['page'](path,title,description,'<div class="editorial client-edition" data-design="editorial">'+content+'</div>')
    # About is rebuilt around the supplied strategic narrative, not appended to the old page.
    about=hero('Corporate / About Essen Steel','Strength with<br>responsibility.','Steel wire and strand made in the Emirates, bringing UAE manufacturing capability and technical collaboration to local and international projects.','original/about-plant-thumb','Essen Steel’s wire and strand manufacturing facility',action('#purpose','Purpose, vision & mission')+action('#values','Core values'))
    about+='<section class="wrap cp-purpose" id="purpose"><div>'+label('Our purpose')+'<h2>To strengthen the foundations<br>of modern life responsibly.</h2><p>Wire and strand support the infrastructure, manufacturing and everyday systems that people depend on.</p></div><div class="cp-purpose-pair"><article>'+label('Our vision')+'<h3>To become one of the world’s top 10 specialised steel wire companies and the most respected green processed steel manufacturer emerging from the GCC.</h3></article><article>'+label('Our mission')+'<h3>To manufacture world-class steel wires and strands through advanced green technology, delivering precision, reliability and continuous innovation, strengthening national industry while advancing towards global leadership.</h3></article></div></section>'
    about+='<section class="wrap cp-company-facts">'+heading('The manufacturing base','Industrial capability.<br>Made in the Emirates.','Essen manufactures high- and low-carbon steel wires and strands, plain and galvanised. The supplied product literature states a plant capacity of 85,000 metric tonnes per annum and a US$50 million investment in the manufacturing facility.')+'<div><article><strong>2016</strong><span>Established in the UAE</span></article><article><strong>85,000 MTPA</strong><span>Declared wire and strand plant capacity</span></article><article><strong>US$50m</strong><span>Declared manufacturing facility investment</span></article></div></section>'
    about+=values()+collaboration()
    about+=f'<section class="wrap ed-people"><div>{label("People & expertise")}<h2>Knowledge across disciplines.<br>Focus on the customer.</h2><p>Technical, quality, production and commercial expertise come together to understand the application, identify challenges and explore available solutions.</p>{action("/innovation/","Explore technical collaboration")}</div>{picture("original/about-people-thumb","Essen Steel team from the company website")}</section>'
    about+='<section class="wrap cp-market-story" id="markets">'+heading('Our markets','Local producer.<br>International outlook.','Essen’s literature identifies markets including the UK, USA, Canada, India, Australia, North Africa and South Africa. The wider market conversation covers the UAE, GCC, Asia, Europe, Africa and North America.')+action('/markets/','Explore the global map')+'</section>'
    about+=endnote('Bring the technical challenge.','Share what your product or project needs the wire or strand to do.','/partnership/','Work with Essen Steel')
    page('about','About Essen Steel | Purpose, Vision, Mission and Values','Discover Essen Steel’s purpose, vision, mission, seven core values, international markets and cross-functional customer collaboration.',about)

    innovation=hero('Innovation','Technical understanding.<br>Shared progress.','Innovation connects what a material must do with the production route, the client’s process and the evidence needed to make a decision.','essen/process-monitoring','Process monitoring within Essen Steel’s manufacturing environment',action('#collaboration','Cross-functional collaboration')+action('#development','Product development'),True)
    innovation+=collaboration()
    innovation+='<section class="wrap cp-development" id="development">'+heading('Collaborative product development','Define. Explore. Validate.','Essen’s workshop and strategy describe product development in collaboration with customers. The starting point is a practical understanding of the requirement.')+'<ol class="ed-route"><li><span>01</span><h3>Define the application</h3><p>Understand operating conditions, product behaviour and downstream equipment.</p></li><li><span>02</span><h3>Explore the options</h3><p>Discuss construction, grade, finish, coating and available production routes.</p></li><li><span>03</span><h3>Agree the evidence</h3><p>Define sampling, test methods, acceptance criteria and required documents.</p></li><li><span>04</span><h3>Review together</h3><p>Connect findings with the client’s process and consider the next development step.</p></li></ol></section>'
    innovation+=f'<section class="wrap ed-product-story"><div>{label("Process technology")}<h2>Technology in service<br>of the requirement.</h2><p>Drawing, inline surface treatment, galvanising, cladding, stranding and low-relaxation processing have different roles within the product range.</p>{action("/technology/","Inside manufacturing")}</div>{picture("essen/digital-control","Manufacturing line controls shown in Essen’s product literature")}</section>'
    innovation+=endnote('Have a technical requirement to resolve?','Connect the relevant people from your team with Essen’s technical and commercial teams.')
    page('innovation','Innovation and Technical Collaboration','Explore Essen Steel’s cross-functional customer collaboration, consultative approach and product development process.',innovation)

    # The document architecture differentiates three kinds of buyer task.
    intro='<section class="wrap ed-library-hero">'+label('Technical resources / Document centre')+'<h1>The information.<br><span>Behind the material.</span></h1><div><p class="ed-lead">Product brochures, management-system certificates, product approvals, environmental information and company policies.</p><p>Brochures are available through business registration. Certification records show their own scope, dates and conditions.</p></div></section>'
    page('downloads','Document Centre | Product Brochures and Certification','Explore Essen Steel product brochures, certification documents, environmental statements and policies. Register to download product literature.',intro+library(DOCUMENTS))
    certs=[d for d in DOCUMENTS if d['category'] not in ['brochures','policies']]
    certintro=hero('Manufacturing / Certifications','The scope.<br>The date.<br><span>The evidence.</span>','Management systems, product conformity, authority records and environmental verification have different purposes. Review the document that applies to your material and procurement requirement.','company/specimen-v1','Steel strand specimens prepared for laboratory testing',action('#management-certificates','Management systems')+action('#environmental','Environmental information'))
    certintro+='<section class="wrap cp-document-note"><p>Dates below follow the supplied documents. A future expiry date does not replace issuer verification, surveillance conditions or a check of the applicable product scope. Editions that have passed their stated expiry are marked for renewal.</p></section>'
    page('certifications','Certifications and Product Environmental Documents','Review Essen Steel ISO 9001, 14001, 45001 and 50001, product conformity, authority records, ICV and environmental verification documents.',certintro+library(certs))

    # Recompose quality as the manufacturing discipline, with separate evidence routes.
    quality=hero('Manufacturing / Quality & Testing','Quality through<br>the production route.','Connect the material specification with manufacturing controls, laboratory checks and traceable documentation.','original/standards-testing-facility-thumb-a','Testing equipment in Essen Steel’s laboratory',action('/certifications/','Certification documents')+action('/policies/','Company policies'))
    quality+='<section class="wrap ed-space">'+heading('Quality in practice','Agree what needs<br>to be demonstrated.')+'<div class="ed-principles">'+''.join(f'<article><span>0{i}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate([('Incoming material','Match the selected wire rod and manufacturing route with the requirements of the finished product.'),('Process and product checks','Define the dimensions, mechanical properties, coating and test methods required by the order.'),('Traceable evidence','Connect the coil or batch identification with inspection records and the purchase specification.')],1))+'</div></section>'
    quality+=f'<section class="wrap ed-lab"><div class="ed-lab-copy">{label("In-house laboratory")}<h2>Measure the property<br>that matters.</h2><p>The supplied literature describes mechanical, metallurgical and chemical testing within the quality-assurance process. Universal testing equipment and extensometers support the assessment of mechanical behaviour.</p><p>Confirm the applicable method, sampling plan and reporting requirements with the technical team.</p>{action("/insights/mill-test-report/","Read the mill test report guide")}</div>{picture("original/standards-testing-facility-thumb-b","Essen Steel laboratory equipment")}{picture("original/standards-testing-facility-thumb-c","Product testing apparatus in Essen Steel’s laboratory")}</section>'
    quality+='<section class="wrap cp-quality-routes"><div>'+label('Certification')+'<h2>Check the scope.</h2><p>Review the system, product or authority document relevant to the requirement.</p>'+action('/certifications/','Explore certifications')+'</div><div>'+label('Policies')+'<h2>Read the commitments.</h2><p>Quality, environment, health and safety, and energy policies.</p>'+action('/policies/','Read company policies')+'</div></section>'
    page('standards','Quality and Laboratory Testing','Explore Essen Steel’s quality approach, laboratory checks, traceability and routes to policies and certification documents.',quality)

    sustainable=hero('Green manufacturing','Responsibility within<br>the production process.','Surface preparation, process control, energy management and material handling are connected parts of wire and strand manufacture.','original/technology-green-side-thumb','Galva Green manufacturing equipment at Essen Steel',action('#green-process','Explore the process')+action('#environmental-information','Product environmental information'),True)
    sustainable+='<section class="wrap ed-space" id="green-process">'+heading('The manufacturing route','Prepare the surface.<br>Control the process.')+'<div class="ed-principles">'+''.join(f'<article><span>0{i}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate([('Mechanical preparation','Essen’s published manufacturing information describes mechanical descaling and surface preparation before wire drawing.'),('Inline E-Phos','Inline electro-phosphating treats the prepared wire within the drawing route, with process control and dosing integrated into the line.'),('Galva Green','Galva Green is the galvanising technology identified in the company’s manufacturing information. The coating requirement remains specific to the product.')],1))+'</div></section>'
    sustainable+=f'<section class="wrap ed-treatment">{picture("essen/galvanising-hall","Essen Steel wire processing and galvanising manufacturing hall")}<div>{label("Energy management")}<h2>A system for<br>energy performance.</h2><p>The supplied ISO 50001:2018 certificate covers the energy management system for the listed manufacturing and supply activities. It states validity from 24 June 2025 to 23 June 2028, subject to annual periodic audits.</p><p>The Energy Policy addresses operational efficiency, responsibilities, reporting, training and review.</p>{action("/documents/iso-50001.pdf","Read the ISO 50001 certificate")}{action("/policies/#energy","Read the Energy Policy")}</div></section>'
    sustainable+='<section class="wrap ed-space" id="environmental-information">'+heading('Product environmental information','Three product scopes.<br>Read the supporting evidence.','The supplied ICIS statements relate separately to LRPC strand, hot-dip galvanised steel wire and spring wire. They reference ISO 14025 and EN 15804:2012+A2:2019+AC:2021.')+'<div class="cp-document-note"><p>Each statement says it is not valid without the corresponding Environmental Product Declaration life-cycle assessment calculations. Those supporting calculations have not yet been supplied. The statements do not, by themselves, establish a low carbon footprint or a comparison with another product.</p></div>'+collection('environmental')+'</section>'
    sustainable+='<section class="wrap ed-measure"><div>'+label('Low carbon footprints')+'<h2>Start with a defined<br>measurement boundary.</h2></div><div><p class="ed-lead">A product’s environmental result needs its declared unit, life-cycle stages, calculation method and verification scope.</p><p>For a procurement assessment, identify the product, reporting period and evidence you need. Discuss the complete EPD and calculations with the team.</p>'+action('/contact/#quote','Request environmental information')+'</div></section>'
    sustainable+='<section class="wrap ed-space">'+heading('Published commitments','Environment. Safety. Energy.')+collection('policies')+'</section>'
    page('sustainability','Green Manufacturing and Product Environmental Information','Explore Essen Steel’s process technology, ISO 50001 energy management and product-specific environmental verification statements.',sustainable)

    # Brochure-specific access journeys. Form submission only succeeds after backend delivery.
    for id,d in BROCHURES.items():
        title=d['title'] if id!='company-brochure' else 'Company Brochure'
        form=f'''<section class="wrap cp-brochure-access"><div class="cp-brochure-cover">{picture('documents/'+id,title+' brochure cover',eager=True)}<h2>{e(title)}</h2><p>{e(d['scope'])}</p></div><div><span class="eyebrow">Product literature</span><h1>Register to<br>download.</h1><p>Provide your business details to access the {e(title)} brochure.</p><form class="cp-brochure-form" data-brochure-form data-brochure="{id}"><div class="quote-fields"><label>Name<input name="name" autocomplete="name" maxlength="100" required></label><label>Company<input name="company" autocomplete="organization" maxlength="180" required></label><label>Work email<input name="email" type="email" autocomplete="email" maxlength="254" required></label><label>Mobile with country code<input name="mobile" type="tel" autocomplete="tel" placeholder="+971 50 123 4567" maxlength="30" required></label><label>Country<input name="country" autocomplete="country-name" maxlength="80" required></label></div><label class="cp-trap" aria-hidden="true">Leave this field empty<input name="website" tabindex="-1" autocomplete="off"></label><p class="cp-form-privacy">Essen Steel will use these details to fulfil your brochure request and respond to relevant product enquiries. <a href="/privacy-policy/">Privacy information</a>.</p><button class="button" type="submit">Register & download <span aria-hidden="true">↓</span></button><p class="cp-form-status" role="status" aria-live="polite"></p><div class="cp-download-result" hidden></div></form><p class="cp-access-help">Need help? <a href="tel:+97125109000">Call +971 2 510 9000</a> or <a href="mailto:sales@essensteel.com">email the sales team</a>.</p></div></section><script src="/assets/brochure-registration.js" defer></script>'''
        page('brochures/'+id,title+' | Register to Download','Register your business details to download Essen Steel’s '+title+' literature.',form)

    # A broader product architecture, supported by the newly supplied literature.
    catalogue='<section class="wrap ed-library-hero">'+label('Products')+'<h1>The material.<br><span>For the requirement.</span></h1><div><p class="ed-lead">Explore the product range by the role it plays.</p><p>Concrete reinforcement. Energy and cable systems. Wire for manufacturing and downstream processing.</p>'+action('/downloads/#brochures','Browse product brochures')+'</div></section>'
    for group in ['Concrete reinforcement','Energy & cable systems','Engineering & industry']:
        catalogue+='<section class="wrap ed-space">'+heading('Product families',group)+'<div class="ed-product-grid">'
        for slug,name,category,desc,brochure,img in PRODUCTS:
            if category!=group:continue
            catalogue+=f'<article><a class="ed-product-image" href="/products/{slug}/">{picture(tile_asset(slug),tile_alt(slug))}</a><div><h2>{e(name)}</h2><p>{desc}</p>{action("/products/"+slug+"/","Explore product")}</div></article>'
        catalogue+='</div></section>'
    catalogue+='<div id="markets">'+map_block()+'</div>'
    page('products','Steel Wire and Strand Products','Explore Essen Steel LRPC strand, PC wire, ACSR core, aluminium-clad wire, cable armouring, galvanised wire and industrial products.',catalogue)
    for slug,name,category,desc,brochure,img in PRODUCTS:
        enquiry='/contact/?product='+quote(name)+'#quote'
        datasheet='/contact/?product='+quote(name)+'&amp;request=datasheet#quote'
        detail_image,detail_caption=PROFILE_IMAGES[slug]
        detail_class='cp-product-cross-section' if slug=='as-wire' else ''
        cover={'pc-wire':('sliders/construction-v1','Completed concrete high-rise construction in Dubai'),'cold-drawn':('tiles/app-manufacturing-v2','Finished wire forms and nails from downstream manufacturing')}.get(slug,(tile_asset(slug),tile_alt(slug)))
        body=hero('Products / '+category,e(name),desc,cover[0],cover[1],action(enquiry,'Discuss Your Specification',True)+action('#specifications','View Specifications')+action(datasheet,'Request a Data Sheet'))
        body+='<section class="wrap cp-product-profile" id="specifications">'+heading('Specification guidance','Understand the material<br>before specifying.')+'<div class="cp-product-evidence"><figure class="'+detail_class+'">'+picture(detail_image,detail_caption)+'<figcaption>'+e(detail_caption)+'</figcaption></figure><dl>'+''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in PROFILES[slug])+'</dl></div><p>Use the product brochure for its dimensional tables and listed grades. Confirm the exact order specification and applicable certification with the technical team.</p>'+action(datasheet,'Request the current product data sheet')+'</section>'
        body+='<section class="wrap cp-product-brief">'+heading('Technical conversation','Specify the material.<br>Describe the process.')+'<div class="cp-product-checks"><article><h3>Product and construction</h3><p>Identify the standard, grade, wire or strand construction, nominal dimensions and intended application.</p></article><article><h3>Mechanical properties and finish</h3><p>Give the required strength, elongation, relaxation or coating requirements applicable to this product.</p></article><article><h3>Packaging and handling</h3><p>Share coil or reel dimensions, pack weight and any limitations at your plant or site.</p></article><article><h3>Tests and documentation</h3><p>Agree test methods, reporting, identification and the current certification scope required for the order.</p></article></div></section>'
        body+=f'<section class="wrap cp-product-doc"><a href="/brochures/{brochure}/">{picture("documents/"+brochure,BROCHURES[brochure]["title"]+" cover")}</a><div>{label("Product literature")}<h2>Get into the detail.</h2><p>The supplied literature contains product information and specification tables. Match the selected row and standard to the exact material you intend to order.</p>{action("/brochures/"+brochure+"/","Register to download",True)}{action("/certifications/","Explore certification documents")}</div></section>'
        page('products/'+slug,name,name+' from Essen Steel. Explore the material, specification requirements, product literature and technical enquiry route.',body)

    markets=hero('Corporate / Markets','Made in the Emirates.<br>Open to the world.','An industrial base in Kizad, close to Khalifa Port, connects the manufacturing conversation with domestic and international supply requirements.','essen/wire-dispatch','Wire coils prepared for dispatch',action('#markets','Explore the map')+action('/partnership/','Plan a supply enquiry'))
    markets+='<div id="markets">'+map_block()+'</div>'+endnote('Plan for the destination.','Give the delivery location, standards, packaging, shipping documents and the date your receiving operation needs the material.')
    page('markets','International Markets | Essen Steel','Explore Essen Steel’s UAE manufacturing base and international market conversation across GCC, Asia, Europe, Africa, North America and Australia.',markets)
    projects=hero('Projects','Start with the design.<br>Connect the material.','Bring the project location, application and specification together with the evidence and delivery programme.','essen/strand-coil','Prestressing strand coil manufactured by Essen Steel',action('/contact/#quote','Discuss your project',True)+action('/sectors/','Explore applications'))
    projects+='<section class="wrap ed-space">'+heading('Project requirements','From specification<br>to site receipt.')+'<div class="ed-principles">'+''.join(f'<article><h3>{t}</h3><p>{d}</p></article>' for t,d in [('Design requirement','Share the wire or strand construction, grade, dimensions and governing standard.'),('Technical approval','Identify the consultant, authority and documentation requirements applicable to the material.'),('Delivery programme','Plan quantities, staged deliveries, packaging, unloading and traceable receipt.')])+'</div></section><div id="markets">'+map_block(True)+'</div>'
    projects+=endnote('A technical project conversation.','Connect the relevant engineering, quality, procurement and receiving requirements with Essen’s team.')
    page('projects','Projects and Technical Enquiries','Discuss wire and strand requirements for infrastructure, construction and industrial projects with Essen Steel.',projects)

    news=hero('News & Insights','Company perspectives.<br>Technical knowledge.','Read practical material guides and follow Essen Steel’s official company updates.','essen/digital-control','Manufacturing process controls at Essen Steel',action('/insights/','Explore technical insights')+action(LINKEDIN,'Follow on LinkedIn'))
    news+='<section class="wrap ed-space">'+heading('Technical reading','Understand the material.')+ctx['stories_grid']()+'</section>'
    news+='<section class="wrap cp-quality-routes"><div>'+label('Company news')+'<h2>Follow Essen Steel.</h2><p>Company announcements and updates are published through the official LinkedIn page.</p>'+action(LINKEDIN,'View company updates')+'</div><div>'+label('Events & meetings')+'<h2>Connect with the team.</h2><p>Discuss a technical meeting, factory visit or industry-event conversation.</p>'+action('/events/','Events & technical meetings')+'</div></section>'
    page('news','News and Insights','Explore Essen Steel technical reading, company updates and opportunities to connect with the team.',news)
    events=hero('Events & meetings','A conversation.<br>With the right people.','For an exhibition meeting, technical discussion or factory-visit enquiry, tell the team what you would like to explore.','essen/drawing-factory','Essen Steel manufacturing line',action('/contact/#quote','Arrange a conversation',True))
    events+=collaboration()+endnote('Planning a technical meeting?','Share the product, the application, the people attending and your preferred timing.')
    page('events','Events and Technical Meetings','Connect with Essen Steel for technical meetings, factory-visit enquiries and industry-event conversations.',events)

    # Policy copy is transcribed from the actual published policy documents.
    policies=json.loads((HERE/'content/policy-text.json').read_text())
    policy='<section class="wrap ed-library-hero">'+label('Corporate / Policies')+'<h1>Commitments.<br><span>In practice.</span></h1><div><p class="ed-lead">Quality, environment, health and safety, and energy.</p><p>Read the published policy text and open the source document for its signatures, issue date and revision.</p></div></section>'
    policy+='<nav class="wrap ed-sector-jumps" aria-label="Policies">'+''.join(f'<a href="#{p["id"]}">{p["title"]}</a>' for p in policies)+'</nav>'
    for p in policies:
        policy+=f'<section class="wrap cp-policy" id="{p["id"]}"><div>{label("Published policy")}<h2>{p["title"]}</h2><p class="cp-policy-meta">{p["date"]} · {p["revision"]}</p>'+''.join('<p>'+e(t)+'</p>' for t in p['paragraphs'])+action('/documents/'+p['document']+'.pdf','Download signed policy')+f'</div><a href="/documents/{p["document"]}.pdf">{picture("documents/"+p["document"],p["title"]+" signed document")}</a></section>'
    page('policies','Quality, EHS and Energy Policies','Read Essen Steel’s published Quality Policy, Environment Health and Safety Policy, and Energy Policy, with signed PDF downloads.',policy)

    # Keep the contact layout; accurately describe the brochure data handling.
    privacy='<section class="wrap ed-space cp-privacy">'+label('Privacy')+'<h1>Your information.</h1><p>Essen Steel receives the details you provide when you send an enquiry or register for product literature. Brochure registration asks for your name, company, email address, mobile number including country code, country and selected brochure.</p><p>These details are used to fulfil the request and respond to relevant product enquiries. Registration does not subscribe you to a marketing newsletter.</p><p>For questions about your information, contact <a href="mailto:sales@essensteel.com">sales@essensteel.com</a>.</p></section>'
    privacy+='<section class="wrap ed-space cp-privacy"><h2>Maps and directions.</h2><p>The contact page displays a map provided by Google. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google’s Privacy Policy</a> applies to that service. Directions open Google Maps.</p></section>'
    page('privacy-policy','Privacy Information','Information about enquiry and brochure registration details provided to Essen Steel.',privacy)
    (HERE/'content/product-register.json').write_text(json.dumps([dict(name=name,url='/products/'+slug+'/',category=cat,description=desc,brochure='/brochures/'+brochure+'/',profile=PROFILES[slug],image='/assets/'+image+'.webp',status='In Review',evidence='Client-supplied product literature; confirm exact order data and current scope') for slug,name,cat,desc,brochure,image in PRODUCTS],indent=2))
    (HERE/'content/document-register.json').write_text(json.dumps(DOCUMENTS,indent=2))
