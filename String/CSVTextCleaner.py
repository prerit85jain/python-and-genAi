def clean_csv_text(text):
    parts = [p.strip("! ").strip() for p in text.split(",") if p.strip()]
    return ", ".join(parts)

print(clean_csv_text("John,, Doe!!, New York "))
