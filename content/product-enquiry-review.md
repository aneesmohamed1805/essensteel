# Product/enquiry review and brochure cover correction

Environment: Cloudflare Pages review. Status: Implemented, awaiting deployed browser verification. Public site and DNS unchanged.

| Screenshot item | Current implementation |
| --- | --- |
| Product specification actions | All eleven product pages have View Specifications, Discuss Your Specification and Request a Data Sheet. Specification links open the technical profile; enquiries preselect the relevant product. |
| Download Data Sheet | Dedicated approved data-sheet files have not been supplied. Brochures remain brochures. Request a Data Sheet preselects the product and request type. Direct Download Data Sheet awaits approved files. |
| Application links | Existing application chapters already link to the wire/strand product supplied by Essen. Retained. |
| Quote capture | Form layout retained; separate specification, quantity, destination and delivery-date fields. Unknown commercial/delivery details may be left blank. Name, company, email, product and specification are required. |
| Form action | Send Enquiry button. Server validation and Mailgun endpoint prepared; no email-app draft redirect or success message unless delivery is accepted. Live delivery awaits Mailgun settings. |
| Descriptive CTAs | Generic Find out more labels replaced by relevant enquiry wording. Existing descriptive homepage actions retained. |
| Call / WhatsApp | Verified 02 510 9000 call route retained. WhatsApp awaits the client’s number. |
| Contact details | Verified Kizad address, sales email and Abu Dhabi landline retained. |
| Brochure thumbnails | Eight product previews now render only the right-hand front cover, divided at the centre fold. Original full PDF bytes are unchanged. |
| Arrows | Directional arrows removed from text links and CTA buttons, including menu links and dynamically created brochure-download links. Dropdown indicators and slider controls retained. |

Run `python render_brochure_covers.py` for these cover-spread assets. The thumbnail register records clip coordinates and PDF hashes. The older complete corporate brochure is not one of these eight spreads; the 2026 corporate cover artwork is not a complete replacement brochure.

Validation: page routes/anchors/assets, structured quote fields, eleven specification anchors, product-aware data-sheet links, mocked enquiry delivery tests, existing brochure-gate tests, eight unchanged PDF hashes and link-arrow checks. No live test messages sent.
