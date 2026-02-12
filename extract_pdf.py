from pypdf import PdfReader
import sys

pdf_path = sys.argv[1] if len(sys.argv) > 1 else 'c:/JDRJ/Golden/Pagina web/docs/PORTAFOLIO DE SERVICIOS GOLDEN 2.pdf'

try:
    reader = PdfReader(pdf_path)
    text = ''
    for page in reader.pages:
        text += page.extract_text() + '\n'
    print(text)
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
