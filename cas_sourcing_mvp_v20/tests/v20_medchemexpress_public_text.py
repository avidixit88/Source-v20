"""Regression guard for v20 MedChemExpress public reader/search ladder parsing.
Run with: PYTHONPATH=. python tests/v20_medchemexpress_public_text.py
"""
from services.page_extractor import _mce_rows_from_public_text

sample = """
Phillyrin | Cytochrome P450 Activator. CAS No: 487-41-2. Purity: 98.82%.
Size, Price, Stock, Quantity. Solid. 5 mg, USD 50, In-stock · Estimated Time of Arrival: April 20;
10 mg, USD 80, In-stock · Estimated Time of Arrival: April 20; 20 mg, USD 140, In-stock;
50 mg, Get quote. Solution. 10 mM * 1 mL in DMSO, USD 58, In-stock.
"""
rows = _mce_rows_from_public_text(sample)
pairs = {(float(r["pack_size"]), r["pack_unit"], float(r["price"])) for r in rows}
assert (5.0, "mg", 50.0) in pairs, pairs
assert (10.0, "mg", 80.0) in pairs, pairs
assert (20.0, "mg", 140.0) in pairs, pairs
assert any(r["product_form"] == "solution" for r in rows), rows
assert all(r["supplier_parser_status"] == "supplier_specific_mce_public_reader_or_search_price_rows_found" for r in rows), rows


# Direct MCE parser must not borrow a solution price for a quote-only solid row.
from bs4 import BeautifulSoup
from services.supplier_specific_parsers import supplier_specific_variant_rows

direct_rows = supplier_specific_variant_rows("MedChemExpress", BeautifulSoup(sample, "html.parser"), sample)
direct_pairs = {(float(r["pack_size"]), r["pack_unit"], float(r["price"]), r["product_form"]) for r in direct_rows}
assert (5.0, "mg", 50.0, "solid/mass") in direct_pairs, direct_pairs
assert (10.0, "mg", 80.0, "solid/mass") in direct_pairs, direct_pairs
assert (20.0, "mg", 140.0, "solid/mass") in direct_pairs, direct_pairs
assert not any(r["pack_size"] == 50.0 and r["pack_unit"] == "mg" and r["price"] == 58.0 for r in direct_rows), direct_rows
assert any(r["product_form"] == "solution" and r["pack_unit"] == "mL" and r["price"] == 58.0 for r in direct_rows), direct_rows

print("v20 MedChemExpress public text regression passed")
