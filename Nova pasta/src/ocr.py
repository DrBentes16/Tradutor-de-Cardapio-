import pytesseract
from PIL import Image

# Configuração do Tesseract (necessário instalar no sistema)
# No Windows: especifique o caminho se necessário:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image_path):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img, lang="por")  # OCR em português
    return text.strip()
