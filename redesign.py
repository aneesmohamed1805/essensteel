"""Content-led page compositions for the December 2026 review edition."""
from html import escape as e
import json
from pathlib import Path

HERE = Path(__file__).parent
DOCUMENTS = json.loads((HERE/'content/recovered-assets.json').read_text())['documents']
CATEGORIES = [('brochures','Brochures'),('product-certificates','Product certification'),('management-certificates','Management systems'),('policies','Policies')]

def upgrade_navigation(html):
    html = html.replace('<a href="/about/">About<span', '<a href="/about/">About Essen Steel<span')
    html = html.replace('<a href="/partnership/">Partnership &amp; Supply', '<a href="/partnership/">Partnership &amp; Supply')
    html = html.replace('<li><a href="/projects/">', '<li><a href="/about/#purpose">Vision &amp; Mission<span aria-hidden="true">↗</span></a></li><li><a href="/sustainability/">Responsible Manufacturing<span aria-hidden="true">↗</span></a></li><li><a href="/projects/">')
    html = html.replace('href="/downloads/">Technical Resources<span', 'href="/downloads/">Document Centre<span')
    html = html.replace('<li><a href="/standards/">', '<li><a href="/downloads/#brochures">Brochures<span aria-hidden="true">↗</span></a></li><li><a href="/standards/">')
    html = html.replace('Request the product data sheet, inspection documents or current certificate scope.', 'Browse brochures, policies and certificate editions, or request the current scope for your order.')
    html = html.replace('src="/assets/about-editorial.webp"', 'src="/assets/original/about-plant-thumb.webp"')
    html = html.replace('src="/assets/green-overview.webp"', 'src="/assets/original/technology-green-side-thumb.webp"')
    html = html.replace('src="/assets/audit-testing.webp"', 'src="/assets/documents/iso-9001.webp"')
    html = html.replace('href="/standards/"><img', 'href="/standards/#certifications"><img')
    html = html.replace('Quality and testing</h3><p>Review the checks, identification and documentation to agree.', 'Quality and certification</h3><p>Explore testing, policy documents and certificate scopes.')
    html = html.replace('src="/assets/catalogue-pc.webp"', 'src="/assets/documents/lrpc-brochure.webp"')
    html = html.replace('Concrete prestressing</h3><p>Explore strand for concrete structures and precast applications.', 'Prestressing strand</h3><p>Explore the product and download its dedicated LRPC brochure.')
    return html

def picture(asset,alt,cls='',eager=False):
    return f'<img class="{cls}" src="/assets/{asset}.webp" alt="{e(alt,quote=True)}" loading="{"eager" if eager else "lazy"}" decoding="async">'

def action(url,label,button=False):
    return f'<a class="{"button" if button else "textlink"}" href="{url}">{e(label)} <span aria-hidden="true">→</span></a>'

def label(text):
    return f'<span class="eyebrow">{e(text)}</span>'

def heading(kicker,title,desc=''):
    return f'<div class="ed-heading">{label(kicker)}<h2>{title}</h2>{"<p>"+desc+"</p>" if desc else ""}</div>'

def hero(kicker,title,desc,asset,alt,links='',dark=False):
    return f'<section class="ed-hero {"ed-dark" if dark else ""}"><div class="ed-hero-copy">{label(kicker)}<h1>{title}</h1><p class="ed-lead">{desc}</p><div class="ed-actions">{links}</div></div><div class="ed-hero-image">{picture(asset,alt,eager=True)}</div></section>'

def document_card(doc,featured=False):
    archive = 'certificates' in doc['category']
    status = 'Historical edition' if archive else ('Published edition' if doc['category']=='policies' else 'Brochure')
    scope = doc['scope']
    return f'''<article class="ed-document {'ed-document-featured' if featured else ''}" data-document data-category="{doc['category']}">
    <a class="ed-document-preview" href="/documents/{doc['id']}.pdf" target="_blank" rel="noopener" aria-label="Open {e(doc['title'],quote=True)} PDF">
    {picture('documents/'+doc['id'],doc['title']+' document cover')}<span>View PDF ↗</span></a>
    <div class="ed-document-copy"><span class="ed-status {'ed-status-archive' if archive else ''}">{status}</span><h3>{e(doc['title'])}</h3><p class="ed-document-scope">{e(scope)}</p><p class="ed-document-note">{e(doc['note'])}</p>
    <a class="textlink" href="/documents/{doc['id']}.pdf" download>Download PDF <span aria-hidden="true">↓</span></a></div></article>'''

def document_grid(category,featured=False):
    return '<div class="ed-document-grid '+('ed-brochures' if featured else '')+'">'+''.join(document_card(d,featured) for d in DOCUMENTS if d['category']==category)+'</div>'

def resource_band(title='The detail behind the product',description='Explore the brochures, policies and certification documents that support your technical review.',doc='company-brochure'):
    d = next(x for x in DOCUMENTS if x['id']==doc)
    return f'<section class="wrap ed-resource-band"><div>{label("Technical resources")}<h2>{title}</h2><p>{description}</p><div class="ed-actions">{action("/documents/"+doc+".pdf","Download "+d["title"],True)}{action("/downloads/","Visit the document centre")}</div></div><a class="ed-band-cover" href="/documents/{doc}.pdf">{picture("documents/"+doc,d["title"]+" cover")}</a></section>'

def endnote(title,copy,url='/contact/#quote',cta='Find out more'):
    return f'<section class="wrap ed-endnote"><div>{label("Talk to Essen Steel")}<h2>{title}</h2><p>{copy}</p></div>{action(url,cta,True)}</section>'

def rebuild(ctx):
    write = ctx['page']
    def page(path,title,description,body):
        write(path,title,description,'<div class="editorial" data-design="editorial">'+body+'</div>')

    # Corporate narrative: purpose, place, people and product literature.
    about = hero('Corporate / About Essen Steel','Local Producer.<br><span>Global Supplier.</span>',
        'Steel wire and strand, manufactured in Abu Dhabi. Bringing material knowledge, production technology and technical collaboration together for the work ahead.',
        'original/about-plant-thumb','Essen Steel manufacturing plant at Kizad',action('#purpose','Our purpose')+action('/products/','Explore the range'))
    about += '<div class="wrap ed-context"><span>Manufacturing since <b>2016</b></span><span>Based in <b>Kizad, Abu Dhabi</b></span><span>Serving <b>UAE and international buyers</b></span></div>'
    about += f'''<section class="wrap ed-purpose" id="purpose"><div>{label('Vision & Mission')}<h2>Manufacturing with<br>the future in mind.</h2></div><div><p class="ed-lead">Essen’s ambition is to develop as a global manufacturer and supplier of high-grade, low- and high-carbon steel wire and strand, creating value through sustainable practices and green technology.</p><p>The company’s published direction connects industrial progress with quality of life and wider economic value. Customer needs, product development and the adoption of manufacturing technology guide that ambition.</p></div></section>'''
    about += f'''<section class="ed-photo-story wrap">{picture('original/about-vision-thumb','Industrial and infrastructure context featured in Essen Steel company information')}<div class="ed-photo-note">{label('A manufacturing base. A wider outlook.')}<h2>Rooted in the UAE.<br>Connected to your project.</h2><p>Kizad’s proximity to Khalifa Port supports road and sea freight planning for local and international supply.</p>{action('/partnership/','Partnership & supply')}</div></section>'''
    about += f'''<section class="wrap ed-people"><div>{label('People & technical collaboration')}<h2>Knowledge that carries<br>through the process.</h2><p>Manufacturing, technical and sales teams work across product selection, production and customer requirements.</p><p>Bring the design standard, application and delivery requirements into the conversation early.</p>{action('/contact/','Talk to the team')}</div>{picture('original/about-people-thumb','Essen Steel team photograph from the company website')}</section>'''
    about += resource_band('Get to know Essen Steel','The company brochure brings together the manufacturing story, product range and application information.')
    page('about','About Essen Steel | Vision, Mission and UAE Manufacturing','Discover Essen Steel’s purpose, people and manufacturing base in Kizad, Abu Dhabi. Download the company brochure.',about)

    # Manufacturing: an actual production route, then original equipment imagery.
    technology = hero('Manufacturing / Overview','The process behind<br>the performance.',
        'Follow steel from wire rod preparation through drawing, coating and stranding to product testing and packing.',
        'original/technology-e-phos-thumb-a','Inline wire processing equipment at Essen Steel',action('#production-route','Explore the production route')+action('/downloads/','Technical resources'),True)
    stages=[('01','Prepare','Mechanical surface preparation and inline treatment prepare the rod for drawing.'),('02','Draw','Successive dies reduce the wire to the diameter specified for its next operation.'),('03','Process','Coating, stranding or stabilisation follow the product’s manufacturing route.'),('04','Verify','Agreed dimensions, mechanical properties and traceability are checked.'),('05','Pack','Coils and reels are identified and prepared for the receiving operation.')]
    technology += '<section class="wrap ed-space" id="production-route">'+heading('The production route','Different products.<br>Purposeful processes.')+'<ol class="ed-route">'+''.join(f'<li><span>{n}</span><h3>{t}</h3><p>{d}</p></li>' for n,t,d in stages)+'</ol></section>'
    technology += f'''<section class="wrap ed-treatment">{picture('original/technology-e-phos-thumb-b','Inline E-Phos processing line')}<div>{label('Surface preparation')}<h2>Inline E-Phos.<br>Integrated into drawing.</h2><p>Essen’s published technology information describes automated process control and chemical dosing for inline electro-phosphating. The treatment prepares phosphate-coated wire within the drawing route.</p><p>The finish and subsequent operations depend on the wire family and the buyer’s process.</p>{action('/products/','Explore the wire range')}</div></section>'''
    lines=[('technology-low-relaxation-line-thumb','Low-relaxation line','Thermo-mechanical treatment is part of the production route for low-relaxation prestressing strand.','/products/pc/'),('technology-aluminimum-cladding-thumb','Aluminium cladding','A hot extrusion process applies an aluminium layer to steel. Specify the construction and intended use when enquiring.','/products/acsr/'),('technology-stranding-line-thumb','Stranding line','Wire is paid off from spools and formed into strand, with lay controlled for the specified construction.','/products/')]
    technology += '<section class="wrap ed-space">'+heading('Manufacturing technology','A closer look at the lines.')+'<div class="ed-line-grid">'+''.join(f'<article>{picture("original/"+img,title)}<div><h3>{title}</h3><p>{desc}</p>{action(url,"Explore product")}</div></article>' for img,title,desc,url in lines)+'</div></section>'
    technology += f'''<section class="wrap ed-green" id="green-manufacturing"><div>{label('Green manufacturing')}<h2>Responsibility begins<br>with the process.</h2><p>Galva Green is the galvanising technology identified in Essen’s manufacturing information. Surface preparation, energy use and resource handling are part of the production story.</p><p>Explore the approach alongside the published Energy and EHS policies.</p>{action('/sustainability/','Responsible manufacturing',True)}</div>{picture('green-overview','Separated steel offcuts and wire coils at a production station')}</section>'''
    technology += f'''<section class="wrap ed-safety">{picture('original/technology-safety-first-thumb','Safety measures within Essen Steel production')}<div>{label('People and process')}<h2>A safe working environment.</h2><p>Equipment selection and working practices form part of Essen’s safety approach. The EHS Policy sets out the company’s published commitments.</p>{action('/documents/ehs-policy.pdf','Download the EHS Policy')}</div></section>'''
    technology += endnote('Make the specification part of the conversation.','Discuss the construction, dimensions, finish, tests and packaging required for your application.')
    page('technology','Manufacturing and Technology','Explore Essen Steel wire drawing, E-Phos treatment, low-relaxation strand, aluminium cladding, stranding and responsible manufacturing.',technology)

    # Quality: distinguish manufacturing controls, policy and dated certificate evidence.
    quality = hero('Manufacturing / Quality','Material.<br>Process.<br><span>Evidence.</span>',
        'Quality starts with the specification and follows the material through production. Explore testing, policies and the documents available for technical review.',
        'original/standards-testing-facility-thumb-a','Testing equipment in Essen Steel’s laboratory',action('#certifications','Explore certificates')+action('#testing','Inside the laboratory'))
    quality += '<section class="wrap ed-space">'+heading('Quality in practice','From incoming rod<br>to the receiving team.')+'<div class="ed-principles">'+''.join(f'<article><span>0{i}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate([('Material selection','Start with the specified rod and the requirements for the finished wire or strand.'),('Process control','Validate the manufacturing route and check the parameters that matter to the product.'),('Traceability','Match coil or batch identifiers to the inspection record and purchase specification.')],1))+'</div></section>'
    quality += f'''<section class="wrap ed-lab" id="testing"><div class="ed-lab-copy">{label('In-house laboratory')}<h2>Test the property<br>that matters.</h2><p>Essen’s standards information describes testing from the incoming rod onwards, using universal testing equipment and extensometers to assess mechanical behaviour.</p><p>Identify test methods, sampling, required results and reporting format when discussing an order.</p>{action('/insights/mill-test-report/','Understanding the mill test report')}</div>{picture('original/standards-testing-facility-thumb-b','Laboratory equipment used to assess wire and strand')}{picture('original/standards-testing-facility-thumb-c','Product testing apparatus at Essen Steel')}</section>'''
    quality += '<section class="wrap ed-space" id="certifications">'+heading('Certification documents','Know what each<br>document covers.','Product conformity and management-system certification answer different questions. Check the standard, facility, product scope and validity.')
    quality += '<div class="ed-archive-note"><strong>Historical certificate editions</strong><p>The recovered files below have passed their stated expiry dates. They are retained for reference. Request the current certificate and applicable scope for a tender or order.</p>'+action('/contact/#quote','Request current certification')+'</div>'
    quality += '<h3 class="ed-subtitle">Product conformity & approval</h3>'+document_grid('product-certificates')+'<h3 class="ed-subtitle">Management-system certificates</h3>'+document_grid('management-certificates')+'</section>'
    quality += '<section class="wrap ed-space" id="policies">'+heading('Working commitments','Quality. Safety. Environment. Energy.','Read the published policy documents and request the latest controlled revision for your supplier assessment.')+document_grid('policies')+'</section>'
    page('standards','Quality, Testing and Certification Documents','Explore Essen Steel laboratory testing, quality policies and dated DCL, ISO and UK CARES certificate downloads.',quality)

    # Downloads: real covers, categorised search and durable local files.
    downloads = '<section class="wrap ed-library-hero">'+label('Technical resources / Document centre')+'<h1>The information.<br><span>Behind the material.</span></h1><div><p class="ed-lead">Company and product brochures. Published policies. Certification documents with their scope and edition clearly identified.</p><p>Find the file you need, or ask our team for the current document required by your specification.</p></div></section>'
    downloads += '<section class="wrap ed-library"><div class="ed-library-tools"><label for="document-search">Find a document<input id="document-search" type="search" placeholder="Search a title, standard or policy…"></label><div class="ed-filter-list" role="group" aria-label="Document categories"><button type="button" data-document-filter="all" aria-pressed="true">All documents <span>11</span></button>'+''.join(f'<button type="button" data-document-filter="{id}" aria-pressed="false">{title}</button>' for id,title in CATEGORIES)+'</div><p class="ed-filter-result" role="status" aria-live="polite">11 documents</p></div>'
    for category,title in CATEGORIES:
        intro={'brochures':'Explore the business and the prestressing strand range. Confirm the applicable product data before specifying.','product-certificates':'DCL and UK CARES files. These historical editions are not evidence of current approval.','management-certificates':'Quality, environmental and occupational health and safety management-system records. The recovered editions have expired.','policies':'Published commitments for quality, environment, health and safety, and energy. Request the latest controlled revision where required.'}[category]
        downloads += f'<section id="{category}" class="ed-doc-section" data-document-section>{heading("Document collection",title,intro)}'+document_grid(category,category=='brochures')+'</section>'
    downloads += '<p id="document-empty" hidden>No documents match your search. Try a standard such as ISO or a topic such as energy.</p></section>'
    downloads += endnote('Need a document for a specific order?','Send the product, standard, required certificate scope and submission date. The team can identify the relevant current documentation.')+'<script src="/assets/documents.js" defer></script>'
    page('downloads','Document Centre | Brochures, Policies and Certificates','Download Essen Steel company and LRPC brochures, Quality, EHS and Energy policies, and historical ISO, DCL and UK CARES documents.',downloads)

    sustainability = hero('Manufacturing / Responsibility','A considered approach<br>to production.',
        'The manufacturing route matters alongside the finished material. Explore Essen’s approach to surface treatment, resource use and workplace responsibility.',
        'original/technology-green-side-thumb','Essen Steel galvanising technology',action('#commitments','Explore the commitments')+action('/documents/energy-policy.pdf','Energy Policy'))
    sustainability += '<section class="wrap ed-space" id="commitments">'+heading('Responsible manufacturing','Three areas of focus.')+'<div class="ed-principles">'+''.join(f'<article><span>0{i}</span><h3>{t}</h3><p>{d}</p>{action(url,cta)}</article>' for i,(t,d,url,cta) in enumerate([('Process technology','Essen’s technology information identifies inline E-Phos and Galva Green within its manufacturing routes.','/technology/','Explore technology'),('Resources and energy','The published environmental commitments address resource use, energy conservation, waste minimisation and pollution prevention.','/documents/energy-policy.pdf','Download Energy Policy'),('People and environment','The EHS Policy sets out commitments relating to workplace health, safety and environmental responsibility.','/documents/ehs-policy.pdf','Download EHS Policy')],1))+'</div></section>'
    sustainability += '<section class="wrap ed-measure"><div>'+label('For your supplier assessment')+'<h2>Ask for evidence<br>at the right scale.</h2></div><div><p class="ed-lead">A facility energy figure and a product environmental declaration answer different questions.</p><p>Define the reporting period, product, facility and assessment boundary your tender requires. Share any verification or reporting format with the enquiry.</p>'+action('/contact/#quote','Discuss your evidence requirements')+'</div></section>'
    sustainability += '<section class="wrap ed-space">'+heading('Policy documents','Read the published commitments.')+document_grid('policies')+'</section>'
    page('sustainability','Responsible Manufacturing | Environment, Energy and Safety','Explore Essen Steel process technology and published environmental, energy, health and safety policies.',sustainability)

    # Product buyers need a visual product sheet, not another stack of generic blocks.
    register=[]
    for name,key,desc,uses in ctx['products']:
        slots=ctx['image_placements']['products/'+key]
        main=slots[0].split('|')[0]; application=slots[1].split('|')[0]; detail=slots[2].split('|')[0]
        sector={'pc':'infra','acsr':'power','spring':'bedding','duct':'telecommunications'}.get(key,'other')
        body=hero('Products / '+name,e(name),e(desc),main,name+' application',action('/contact/#quote','Discuss your specification',True)+action('/downloads/','Technical documents'))
        body+=f'<section class="wrap ed-product-story"><div>{label("The application")}<h2>Where the material<br>does its work.</h2><p class="ed-lead">{e(ctx["application_examples"][key])}</p>{action("/sectors/#"+sector,"Explore applications")}</div>{picture(application,ctx["sector_image_descriptions"].get(sector,uses+" application"))}</section>'
        body+=f'<section class="wrap ed-specification">{picture(detail,name+" detail and specification context")}<div>{label("Before you order")}<h2>Start with the<br>specification.</h2><p>{e(ctx["product_notes"][key])}</p><ul><li>Product designation and governing standard</li><li>Dimensions, mechanical properties and finish</li><li>Quantity, packaging and delivery destination</li><li>Testing, traceability and required documents</li></ul>{action("/contact/#quote","Send your requirements",True)}</div></section>'
        doc='lrpc-brochure' if key=='pc' else 'company-brochure'
        body+=resource_band('Literature for your technical review','Read the published brochure, then confirm the product data and current certification applicable to your order.',doc)
        page('products/'+key,name,name+' from Essen Steel in Abu Dhabi. Explore applications, specification requirements and downloadable literature.',body)
        register.append({'name':name,'url':'/products/'+key+'/','category':uses,'approved_datasheet':'Not supplied; brochure reference only','dimensions':'Confirm against current approved data sheet','coating':'Confirm for product and order','packaging':'Confirm for order','applications':desc,'certification':'Current product scope required','brochure':'/documents/'+doc+'.pdf','photography':main,'status':'In Review'})
    (HERE/'content/product-register.json').write_text(json.dumps(register,indent=2))

    # Catalogue has an intentionally different, browsable composition.
    catalogue = '<section class="wrap ed-library-hero">'+label('Products')+'<h1>Choose by material.<br><span>Understand the application.</span></h1><div><p class="ed-lead">Six product families. Different jobs to do.</p><p>Explore what Essen supplies, where it is used and which details belong in your specification.</p>'+action('/downloads/#brochures','Product literature')+'</div></section>'
    catalogue += '<section class="wrap ed-space"><div class="ed-product-grid">'
    for i,(name,key,desc,uses) in enumerate(ctx['products'],1):
        asset=ctx['image_placements']['products'][i].split('|')[0]
        catalogue+=f'<article><a class="ed-product-image" href="/products/{key}/">{picture(asset,uses+" application")}<span>0{i}</span></a><div>{label(uses)}<h2>{e(name)}</h2><p>{e(desc)}</p>{action("/products/"+key+"/","Explore product")}</div></article>'
    catalogue+='</div></section>'+resource_band('Explore the complete literature','Company information and product literature, together with policies and certificate records.')
    page('products','Steel Wire and Strand Products','Explore PC strand, ACSR steel core, galvanised wire, mattress spring wire, duct wire and specialist wires manufactured by Essen Steel.',catalogue)

    # Application chapters keep the buyer's system distinct from Essen's material.
    applications=hero('Industries & applications','A material.<br>Many roles to play.','From compression in a concrete girder to reinforcement within an overhead conductor. Start with the application, then identify the wire or strand.', 'sector-infrastructure','Infrastructure and concrete construction',action('#infra','Explore the applications'))
    applications+='<nav class="wrap ed-sector-jumps" aria-label="Applications on this page">'+''.join(f'<a href="#{key}">{title}</a>' for key,title,*_ in ctx['sector_details'])+'</nav>'
    applications+='<div class="wrap ed-sector-chapters">'
    for i,(key,title,asset,copy,product,productlabel) in enumerate(ctx['sector_details']):
        actual=ctx['image_placements']['sectors'][i+1].split('|')[0]
        extra=''
        if key=='other':
            extra='<ul><li>Fencing wire for mesh, chain-link and barbed-wire processing</li><li>Wire for gabion fabrication and agricultural mesh</li><li>Trellis and vineyard support applications</li><li>Wire formed into garden-cover hoops</li></ul><p>These are downstream applications. Specify the wire Essen supplies separately from the fabricated fence or finished system.</p>'
        elif key=='power':
            extra='<p>For aluminium-clad steel, overhead ground wire or cable armouring requirements, share the full designation and applicable standard so the technical team can identify the product and documentation.</p>'
        applications+=f'<section id="{key}" class="ed-sector-chapter">{picture(actual,ctx["sector_image_descriptions"][key])}<div>{label("0"+str(i+1)+" / Application")}<h2>{title}</h2><p class="ed-lead">{copy}</p>{extra}<p>{ctx["sector_context"][key]}</p>{action("/products/"+product+"/",productlabel)}</div></section>'
    applications+='</div>'+resource_band('From application to specification','The literature provides a starting point. Confirm the current grade, construction and dimensions with your project team.','lrpc-brochure')
    page('sectors','Industries and Applications','Explore steel wire and strand in construction, infrastructure, power, telecoms, agriculture, fencing, engineering and bedding.',applications)

    partnership=hero('Corporate / Partnership & Supply','A better brief.<br>A better supply conversation.','Connect the design requirement with the production, documentation and delivery details that make an order workable.','slot-supply-0','Wire and strand supply context',action('/contact/#quote','Discuss your requirements',True))
    partnership+='<section class="wrap ed-space">'+heading('Working together','Bring the whole requirement<br>into the conversation.')+'<div class="ed-principles">'+''.join(f'<article><span>0{i}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate([('Technical brief','Provide the product, standard, grade, diameter, coating and required mechanical properties.'),('Evidence and approval','Identify the tests, certificates and consultant or authority review required for the material.'),('Delivery and handling','Share quantities, delivery windows, destination and any limits on coil dimensions or unloading.')],1))+'</div></section>'
    partnership+=f'<section class="wrap ed-product-story"><div>{label("From your process to ours")}<h2>Specify how the<br>material will be used.</h2><p>For a production line, tell us how the wire feeds, forms or passes through your equipment. For a construction site, share the installation sequence and storage arrangements.</p><p>These details belong alongside the material specification.</p>{action("/products/","Find your product family")}</div>{picture("slot-use-2","Wire feeding and forming equipment")}</section>'
    partnership+=f'<section class="wrap ed-specification">{picture("slot-supply-1","Steel coils secured for transport")}<div>{label("Receipt and delivery planning")}<h2>Plan for the<br>receiving operation.</h2><p>Essen’s Kizad location supports domestic and international supply discussions. Give the destination and documentation requirements when enquiring.</p><ul><li>Delivery location and requested date</li><li>Coil, reel or pack requirements</li><li>Material identification and inspection documents</li><li>Staged delivery, unloading and storage constraints</li></ul>{action("/contact/#quote","Start a supply enquiry",True)}</div></section>'
    partnership+=resource_band('Prepare your technical review','Browse company and product literature, policies and certificate editions before sending the enquiry.')
    page('partnership','Partnership and Supply','Discuss steel wire and strand specifications, documentation, packaging and delivery requirements with Essen Steel.',partnership)

    # Refresh the home as a composed introduction, retaining the working slider.
    home=ctx['homepage_hero']()
    home+='<section class="wrap ed-home-intro"><div>'+label('Essen Steel / Abu Dhabi')+'<h2>From a manufacturing base.<br><span>To the work that matters.</span></h2></div><div><p class="ed-lead">Wire and strand for concrete structures, overhead conductors and industrial production.</p><p>Explore the material, understand the process and find the technical information behind your selection.</p>'+action('/about/','Discover Essen Steel')+'</div></section>'
    home+='<section class="ed-home-process"><div class="wrap">'+heading('Our process','A specification.<br>A connected production route.')+'<ol class="ed-route">'+''.join(f'<li><span>{n}</span><h3>{t}</h3><p>{d}</p></li>' for n,t,d in stages)+'</ol>'+action('/technology/','Inside manufacturing')+'</div></section>'
    home+=ctx['factory'].replace('Wire drawing, stranding and quality checks support the production of steel wire and strand for a range of applications.','Explore the surface treatment technologies, resource considerations and published policies behind Essen’s manufacturing approach.').replace('href="/technology/"','href="/sustainability/"')
    home+='<section class="wrap ed-space">'+heading('Our products','The right material.<br>For the next operation.')+'<div class="ed-home-products">'
    for i,(name,key,desc,uses) in enumerate(ctx['products']):
        asset=ctx['image_placements'][''][i].split('|')[0]
        home+=f'<a href="/products/{key}/">{picture(asset,uses+" material or application")}<div><span>0{i+1}</span><h3>{e(name)}</h3><span aria-hidden="true">↗</span></div></a>'
    home+='</div></section>'
    home+='<section class="wrap ed-space">'+heading('Applications','Material within<br>the wider system.')+'<div class="ed-home-applications">'
    for title,slug,asset in [('Infrastructure','infra','home-infra'),('Power transmission','power','home-power'),('Bedding','bedding','home-bedding')]:
        home+=f'<a href="/sectors/#{slug}">{picture(asset,title+" application")}<span>{title} ↗</span></a>'
    home+='</div>'+action('/sectors/','Explore all industries & applications')+'</section>'
    home+='<section class="wrap ed-home-evidence"><div>'+label('Knowledge & evidence')+'<h2>Find the information<br>behind the decision.</h2><p>Company and product literature, policy commitments and certificate records, organised for your review.</p>'+action('/downloads/','Explore the document centre',True)+'</div><div class="ed-home-covers">'+''.join(f'<a href="/documents/{id}.pdf">{picture("documents/"+id,title+" cover")}<span>{title} ↓</span></a>' for id,title in [('company-brochure','Company brochure'),('lrpc-brochure','LRPC brochure')])+'</div></section>'
    home+='<section class="wrap ed-home-dual"><div>'+label('Technical collaboration')+'<h2>Product data.<br>Project requirements.</h2><p>Bring the standard, grade, dimensions and evidence your design calls for.</p>'+action('/downloads/','Technical resources')+'</div><div>'+label('Partnership & supply')+'<h2>A better supply<br>conversation.</h2><p>Discuss quantities, packaging, destination and the delivery window.</p>'+action('/partnership/','Work with us')+'</div></section>'
    home+='<section class="wrap ed-home-insights"><div class="row">'+heading('Insights','Material knowledge.')+action('/insights/','View all insights')+'</div>'+ctx['stories_grid'](homepage=True)+'</section>'
    page('','Steel Wire and Strand Manufacturer in Abu Dhabi','Explore Essen Steel products, manufacturing technology, brochures, policies and certification documents. Based in Kizad, Abu Dhabi.',home)
