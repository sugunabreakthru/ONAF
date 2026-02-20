# Mock ONDC Adapter Service
# Translates general AgriONDC JSON data into Beckn protocol standards (search, select, init, confirm)

def adapt_to_beckn_search(products_qs):
    # Mock adapting products to Beckn catalog format
    catalog = {
        "bpp/descriptor": {"name": "AgriONDC BPP"},
        "bpp/providers": []
    }
    
    for product in products_qs:
        catalog["bpp/providers"].append({
            "id": str(product.farmer.id),
            "items": [{
                "id": str(product.id),
                "descriptor": {"name": product.title},
                "price": {"currency": "INR", "value": str(product.price_per_unit)}
            }]
        })
        
    return catalog
