# Essen Steel content recovery and redesign

Review date: 7 December 2026. Status: In Review. Implementation environment: Cloudflare Pages review, https://essensteel-git-review.pages.dev/. Source repository: aneesmohamed1805/essensteel, review branch. No production or DNS change.

## Environments and implementation

The public source inspected was https://www.essensteel.com/. Its rendered dependencies identify WordPress, Bridge and Bridge Child themes, Elementor, Bridge Core, Slider Revolution, Contact Form 7, BSK PDF Manager and Qi Addons. These are observed assets, not an authenticated plugin inventory or a security assessment. Pantheon could not be opened by the research service during this review. Prior repository notes identify Blocksy and Stackable on Pantheon, which must not be confused with the public Bridge site. The edited environment is the standalone Python-generated static review site, with no WordPress dependency. Cloudflare Pages serves the committed public directory with no build command. The recovery workflow retrieves public source assets into the review branch. Old Worker build failures are separate from the Pages deployment.

## Reconciliation

| Public source | Recovered subject | Review implementation | Status |
| --- | --- | --- | --- |
| /about/ | Company, combined Vision & Mission, plant, people, Kizad/Khalifa Port location, brochure | Purpose-led About composition; company brochure linked directly; no invented separate mission statement | Implemented, In Review |
| /technology/ | Inline E-Phos, Galva Green, safety, low-relaxation line, aluminium cladding, stranding | Production-route overview and equipment cards using original photographs | Implemented, In Review |
| /standards/ | Quality, business excellence, health and safety, environment, energy, testing | Quality page with laboratory story, policy cards and scoped certificate collections | Implemented, In Review |
| /about/, /sectors/ | Company brochure and LRPC brochure | Both PDFs self-hosted, real cover previews, product and company links | Implemented, awaiting rendered verification |
| /standards/ | Quality, EHS and Energy policies | All three original PDFs self-hosted with thumbnails and edition notes | Implemented, awaiting rendered verification |
| /standards/ | DCL x2, ISO x3, UK CARES pack | All six PDF files self-hosted; product and management-system collections kept distinct | Implemented, historic validity identified |
| /sectors/ | Construction, power, fencing, farming, engineering | Seven application chapters including telecoms and bedding; downstream fence/mesh/trellis applications distinguished from supplied wire | Implemented, In Review |
| /projects/ and three portfolio_page URLs | Riyadh City South Phase 1, Downtown Views 2, Deira Mall | Source records retained below for client review; existing project enquiry page retained | Held pending supply role and publication permission |
| /contact/ | Address, telephone, email, location | Existing form layout, contact details and map route retained | Retained; form routing still requires Mailgun integration |
| Public footer | Newsletter | No inactive signup added | Held pending signup service and consent workflow |

The eleven source PDF paths have exact redirect entries to their new self-hosted locations. Their original bytes and SHA-256 checksums are recorded in recovery-receipts.json. Brochure covers and certificate previews are rendered from the actual source files. Thumbnails do not imply current certification. UK CARES shows the product certificate page rather than its covering letter.

## Claims and evidence register

| Exact source wording / issue | Source, scope and date | Decision and approval status |
| --- | --- | --- |
| “since 2016” | https://www.essensteel.com/about/, corporate manufacturing history, inspected 2026-12-07 | Reintroduced as manufacturing start year; In Review, not independently client-approved this turn |
| “Local Producer / Global Supplier” and combined Vision & Mission passage | https://www.essensteel.com/about/, corporate aspiration, inspected 2026-12-07 | Purpose restored as an aspiration, paraphrased. Not claimed as achieved market leadership. New text In Review |
| “79,200 MTPA”; “90,000 MTPA by end of 2021”; “564,000 Square Feet” | Public About page, facility/capacity, inspected 2026-12-07 | Capacity held. Corporate brochure instead states 72,000 MTPA and 90,000 target by 2025; LRPC brochure refers to 2024. Confirm installed vs annual output and land vs built-up area |
| “35 Million USD”, “100+ years”, first-in-GCC triple certification | Public About and corporate brochure, historical commercial statements, inspected 2026-12-07 | Held pending current client evidence and wording approval |
| “chemical-free”, “zero impact on the environment”, “heat input levels to 30%”, “highest DV in the world” | https://www.essensteel.com/technology/, galvanising claims, inspected 2026-12-07 | Not repeated as verified benefits. Need boundary, comparison, period and technical verification |
| Inline E-Phos, Low Relaxation Line, Aluminium Cladding Line, Stranding Line, Galva Green | Public Technology page and brochure, process names, inspected 2026-12-07 | Descriptive process coverage restored for review. Confirm current equipment and product availability |
| “500 KN and 50 KN”, “100%” in-house testing coverage | https://www.essensteel.com/standards/, lab equipment/capability, inspected 2026-12-07 | General lab narrative only. Hold ratings, universal coverage and current inventory until confirmed |
| Certificate expiry dates | Actual PDFs linked from public Standards, examined 2026-12-07 | Recovered files labelled historical; do not claim current certification |
| Original product specification tables | Company and LRPC brochures, historical ranges/standards | PDFs retained intact; web product pages do not promote tables as current approved data sheets |
| ICV and RTA marks illustrated in brochures | Corporate brochure pp. 4–5; LRPC brochure p. 4 | Do not extract into current approval badges without actual current certificate and scope |
| Solar energy percentage previously discussed | Not established by the public pages reviewed this turn | No new quantitative solar claim added; obtain current scoped Emerge evidence |

## Certificate register

| Document | Issuer | Scope / classification | Dates in recovered file | Publication handling |
| --- | --- | --- | --- | --- |
| CL19020721 | Dubai Central Laboratory, Dubai Municipality | Product conformity; ASTM A416/A416M:17a; low-relaxation seven-wire strand; attached size/grade scope | Valid until 26 Nov 2021 | Historical download. Old website incorrectly labels this link BS; new title follows actual PDF |
| CL19020722 | Dubai Central Laboratory, Dubai Municipality | Product conformity; BS 5896:1980 Amd.1; prestressing strand; attached size/grade scope | Valid until 26 Nov 2021 | Historical download. Old website incorrectly labels this link ASTM; new title follows actual PDF |
| ISO 9001:2015, 12 100 58133 TMS | TÜV SÜD Management Service GmbH | Quality management; manufacturing and supply of named wire/strand categories at Essen facility | 24 Jun 2019–23 Jun 2022 | Historical management-system document |
| ISO 14001:2015, 12 104 58133 TMS | TÜV SÜD Management Service GmbH | Environmental management; same named manufacturing/supply scope | 24 Jun 2019–23 Jun 2022 | Historical management-system document |
| ISO 45001:2018, 12 117 58133 TMS | TÜV SÜD Management Service GmbH | Occupational health and safety management; same named manufacturing/supply scope | 24 Jun 2019–23 Jun 2022 | Historical management-system document |
| CARES 201201 | UK Certification Authority for Reinforcing Steels | Product conformity, BS 5896:2012, plain seven-wire strand up to 1860 MPa, 9.3–15.7 mm | Expired 31 Dec 2021 | Historical pack, preserved in full |
| CARES 1741 | UK Certification Authority for Reinforcing Steels | Quality management, BS EN ISO 9001:2015; high tensile strand for prestressed concrete | Expired 12 Jan 2024 | Same historical pack, separate scope/date identified |

Certificate scope is not extended to every Essen product. Renewal status was not independently established. Current certificates are required before changing status to current or adding certification marketing badges.

## Legacy projects for confirmation

- /portfolio_page/title-placeholder-for-third-project/: Riyadh City South Phase 1, Abu Dhabi. Public page names NBHH, ADHA/Aldar and Mott MacDonald. Essen material, quantity, dates, supply role and image permissions not recorded.
- /portfolio_page/title-placeholder-for-second-project/: Downtown Views 2, Dubai. Public page names China State Construction Engineering, EMAAR and Arch Group. Same evidence gaps.
- /portfolio_page/title-placeholder-for-first-project/: Deira Mall, Dubai. Public page names United Engineering Construction, Nakheel and Ted Jacob Engineering Group. Same evidence gaps.
- User-mentioned Al Khail–Hessa bridge, DEWA main building, Oman–Dubai border fence, Al Shindagha, Trade Centre bridge and Jubail Island also require documented Essen supply role and publication permission before named case studies.

## Design research

Reviewed official sites on 2026-12-07. These are design and information-architecture references; their photographs, branding and claims are not reused.

- CMC, USA: https://www.cmc.com/ — large industrial/application imagery, visual menu pathways and buyer resources.
- British Steel, UK: https://www.britishsteel.co.uk/ — clear company purpose, market routes, product literature and certifications near entry points.
- Bekaert, Belgium: https://www.bekaert.com/ — distinct markets, core competencies, innovation, purpose and sustainability narratives.
- voestalpine Wire Technology, Austria: https://www.voestalpine.com/wiretechnology/en/service/download-center/ — separate product literature, entity-scoped certificates and company/compliance documents.
- Earlier user reference RAI International remains the basis for the rich mega-menu interaction, adapted to Essen’s Exo, orange, black, grey and white system.

Result: varied editorial compositions, original plant/line/lab photography, purpose story, product sheets, application chapters and an actual PDF document library. Existing utility/contact routes and enquiry form layout remain. No new brand tagline adopted.

## Review and launch decisions

Keep staging noindex/nofollow, robots block and X-Robots-Tag. No public-domain canonical or sitemap activation during review. Before launch: current certificates and policy revisions, approved product data sheets, corporate copy approval, project evidence and image rights, working Mailgun endpoint and tested delivery, privacy/cookie review, final canonicals/sitemap/indexability and redirects. Production publication remains a separate explicit authorisation.

## Verification completed

- Python generator executed successfully. A pre-existing unescaped inline CSS brace error was fixed so source generation is reproducible.
- Generated 23 pages. Checked one H1, title, meta description and staging robots directive on each; checked local page links, fragments and image references against repository files.
- Confirmed all eleven PDFs and their eleven actual document thumbnails exist in the repository. Recovery receipts contain file sizes, page counts and byte checksums. Source files remain unchanged.
- Confirmed eleven exact legacy PDF redirect entries. Redirect serving still requires final launch-domain verification.
- Cloudflare Pages deployment succeeded. Desktop browser review covered Home, About, Manufacturing, Quality/certificate collection and Document Centre.
- Document categories returned three management-system records; search for 45001 returned one. All eleven records are present. Visible document preview images loaded.
- At 390px viewport, About, Manufacturing, ACSR product and Document Centre showed no horizontal document overflow. The mobile document cards and scrollable mega menu were inspected. Escape closed the open menu.
- Desktop mega-menu and corporate links inspected; Manufacturing includes Overview, Green Manufacturing, Brochures, Quality and Document Centre. Contact form layout retained; no submission or routing test performed because Mailgun integration remains outstanding.
- Content approval remains In Review even where implementation and browser behaviour have been Verified. Current certification and other held claims remain open decisions.
