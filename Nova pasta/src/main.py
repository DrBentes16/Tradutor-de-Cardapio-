from camera import capture_image
from ocr import extract_text
from translator import translate_text

def main():
    print("=== Menu Translator ===")
    
    # 1. Captura a imagem
    img_path = capture_image()

    # 2. Extrai o texto do cardápio
    print("Extraindo texto...")
    original_text = extract_text(img_path)
    print(f"\nTexto detectado:\n{original_text}")

    # 3. Tradução
    print("\nTraduzindo para inglês...")
    translated_text = translate_text(original_text, target_lang="en")
    print(f"\nTexto traduzido:\n{translated_text}")

if __name__ == "__main__":
    main()
