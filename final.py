from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict

converter = PdfConverter(artifact_dict=create_model_dict())
rendered = converter("sastra_6.pdf")

# .markdown gives you structured text that is 100% editable
# You can then convert this to HTML easily
import markdown
editable_html = markdown.markdown(rendered.markdown, extensions=['tables'])

with open("editable_sastra.html", "w") as f:
    f.write(editable_html)

from paddleocr import PaddleOCR

# This detects tables, headers, and paragraphs as separate editable blocks
ocr = PaddleOCR(lang='en', structure_table=True) 
result = ocr.ocr("sastra_6.pdf", cls=True)

# You can now loop through 'result' and extract text into a clean template