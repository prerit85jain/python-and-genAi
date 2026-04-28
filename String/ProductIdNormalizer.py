def normalize_product_ids(ids):
    return [id.upper().replace("_", "-") for id in ids]

print(normalize_product_ids(["prod-001", "PROD_002", "prod-003"]))
