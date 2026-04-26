# CAS Sourcing & Procurement Intelligence MVP v20

Streamlit MVP for CAS-number sourcing/procurement workflows.

## v20 focus

v20 builds on v18 with an isolated MedChemExpress adapter/fallback while preserving the AbMole, ApexBio, and TargetMol regression guards:

- Card-level CAS-gated product link expansion so search-page CAS noise does not validate unrelated product links.
- Wrong-CAS product identity rejection when a product page declares a different CAS in its identity block.
- Supplier search pages are treated as navigation/discovery pages, not verified price pages.
- Supplier-specific parser profiles are still used for quantity/price extraction once a product page is reached.
- Deferred product-name retry pass: after any supplier confirms the product name, earlier suppliers with weak CAS search pages can be retried using product-name probes.
- Product-level evidence exports include identity reason, observed CAS numbers, and price lead type for auditability.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy

Push the full folder structure to GitHub and deploy `app.py` on Streamlit Cloud.
Use Python 3.12 for the most stable deployment path.


## v20 regression guards

- Mass pack rows now win over nearby DMSO solution text, so largest solid packs stay model-eligible.
- Supplier/MCE price regex handles both `$50` and `USD 50` formats.
- Verified ladder rows from price-first suppliers are parsed as HIGH-confidence same-table pairs.
- Charts keep candidate price leads visible while the desired-quantity model only uses verified CAS/product rows.


## v20 MedChemExpress fallback

MedChemExpress can expose the correct product page and public size/price rows while direct product-page fetches are blocked or JS/session dependent. v20 parses CAS-page/product-hop discovery evidence such as `5 mg, USD 50, In-stock` as medium-confidence verified catalog evidence only when the discovery context is CAS-confirmed.
