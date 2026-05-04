from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
import markdown

# 1. Convert PDF/Image to Markdown
converter = PdfConverter(artifact_dict=create_model_dict())
rendered = converter("sastra_6.pdf") 

# 2. Add custom CSS for colors and layout
custom_css = """
<style>
    body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: auto; padding: 20px; }
    h1 { color: #2c3e50; border-bottom: 2px solid #3498db; }
    table { width: 100%; border-collapse: collapse; margin: 20px 0; }
    th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
    th { background-color: #f2f2f2; color: #2c3e50; }
    .pii-redacted { color: red; font-weight: bold; }
</style>
"""

# 3. Combine into editable HTML
html_body = markdown.markdown(rendered.markdown, extensions=['tables'])
final_html = f"<html><head>{custom_css}</head><body>{html_body}</body></html>"

with open("editable_sastra.html", "w", encoding="utf-8") as f:
    f.write(final_html)