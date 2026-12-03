# Fragrance Select

Make Your Mark.

## Approved design
Black and gold header and navigation; cinematic amber bottle hero; four gold-bordered category tiles with approved men's, women's, unisex and gift-set photography; ivory Featured Selection banner with centered gold FS monogram; ivory product cards with gold borders and buttons. Do not alter this baseline without approval.

## Development
Static responsive storefront, then verified catalog, search, wishlist, cart, supplier and checkout integration. Sample prices are illustrative. Approved images must be imported before visual acceptance. No live checkout yet.

## Catalog management (owner only)
The public repository must never contain wholesale costs, private feeds, API keys, customer data, or supplier credentials, including in commit history. Keep working data outside the repository. Run `python tools/manage_catalog.py review /private/catalog.json` locally to review gross margin before fees and shipping. Run `python tools/manage_catalog.py export /private/catalog.json --output /private/reviewed-public.json` to produce an allowlisted export of explicitly approved, in-stock products. Review that output before committing it to catalog/public-products.json. Exporting does not publish anything. The public storefront is not yet connected to this export. Run tests with `python -m unittest discover -s tools -p 'test_*.py'`. No hosted admin dashboard or authentication is configured yet.
