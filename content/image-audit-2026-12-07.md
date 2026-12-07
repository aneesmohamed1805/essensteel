# Essen Steel image audit

Environment: GitHub review branch / Cloudflare Pages staging. Date: 7 December 2026.

## Scope

Reviewed the imagery used across 43 generated pages, all fourteen mega-menu cards and all nine slider scenes. The accompanying image-audit-inventory.json records image/artwork references and page contexts, including lazy slider assets and CSS backgrounds. Logos, maps and genuine document thumbnails are distinguished from photographs and application visuals.

## Corrections completed

- Removed all six generated factory refinements from rendered-page references. Factory exterior, hall, machinery, treatment line, stock, laboratory and meeting scenes now use original client photographs. No added coils, machines, people or enlarged halls. Originals receive only orientation correction, resizing and WebP compression; restrained light and colour presentation is applied in CSS.
- Confirmed the homepage green-manufacturing photograph is the real source 20200101_151531.jpg. The physical equipment/layout is not reconstructed.
- Replaced the grainy ACSR cut-out and several weak product details with source-based product photographic enhancements. Preserved the drum/material form rather than depicting a complete ACSR conductor. Exact technical dimensions, grades and construction remain governed by the approved product literature.
- Used original high-resolution photographs for strand, spring assemblies, wire take-up, inline controls, guarded equipment, reel equipment and test specimens. Retained the authentic AS-wire section view at a controlled size; no generated technical cross-section.
- Removed repeated body photographs: the laboratory overview and specimen detail are now different original photographs. Replaced a repeated ISO 9001 hero preview with an authentic specimen photograph so the certificate appears once in its document collection.
- Kept fourteen distinct mega-menu card images and distinct images within each rendered page body. Shared subject assets across different pages remain intentional; repeated navigation is excluded from the body-duplication check.
- Confirmed product/application tile containers retain their proportions and use cover cropping. Source product imagery remains beside specification guidance.

## Authenticity boundaries

Reference-based bridge/rail/building scenes are application context, not documentary proof that Essen supplied the pictured structure. The Etihad Rail wording remains limited to the documented micro-station/platform hollow-core slab contribution. The downstream cable-manufacturing slider depicts manufacturers using wire, not Essen’s own factory. Generic port, fencing, bedding, duct and agricultural scenes describe applications or logistics and are not company-facility photographs.

Company photographs are historical supplied sources. Their visible inventory is not a present-day stock or capacity claim. Certification thumbnails reproduce actual documents; no generated certificate, seal, test result or accreditation is used. Product photographic enhancements require technical review before permanent publication if any visible material detail is questioned.

## Validation

Static checks passed for all 43 pages, 28 document records, 9 brochure registration routes, 19 ungated PDF documents, image references, links, anchors, metadata and staging robots. Automated body-image checks found no duplicate image paths after correction. Desktop and mobile checks passed on the deployed review site: sharp ACSR detail image, responsive specification layout without horizontal overflow, distinct menu photographs, authentic manufacturing hero and the original green-manufacturing background. Cloudflare Pages deployment succeeded. No production website or DNS changes are included.

## Source records

- [Complete image inventory](image-audit-inventory.json)
- [Company photograph sources and hashes](company-imagery-register.json)
- [Product-detail references, saved assets and enhancement prompts](product-detail-imagery-register.json)
- [Bridge and contextual visual prompts](polished-imagery-register.json)

Product enhancements used the built-in image-generation tool; company facility scenes use direct source photos with pixel-preserving display styling.
