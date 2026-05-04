
from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
import markdown

converter = PdfConverter(artifact_dict=create_model_dict())
rendered = converter("sastra_6.pdf")
full_content = rendered.markdown 
html_output = markdown.markdown(full_content)

with open("sastra_6.html", "w", encoding="utf-8") as f:
    f.write(html_output)