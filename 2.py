import fitz

doc = fitz.open("sastra_6.pdf")
html_content = ""

for page in doc:
    # "html" format includes basic positioning and images
    html_content += page.get_text("html")

with open("sastra_6.html", "w", encoding="utf-8") as f:
    f.write(html_content)

# Load the generated HTML
with open("sastra_6.html", "r", encoding="utf-8") as f:
    data = f.read()

# Dictionary of things to swap
replacements = {
    "FEBIN B": "CANDIDATE NAME",
    "121000123": "REG_NO_REDACTED",
    "9.85": "X.XX"
}

# Apply changes
for old, new in replacements.items():
    data = data.replace(old, new)

# Save the edited HTML
with open("sastra_6_edited.html", "w", encoding="utf-8") as f:
    f.write(data)

from weasyprint import HTML
HTML("sastra_6_edited.html").write_pdf("final_cleaned_document.pdf")