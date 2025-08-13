import cv2

def capture_image(output_path="captured_menu.jpg"):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Não foi possível acessar a câmera.")

    print("Pressione 'SPACE' para capturar a imagem ou 'ESC' para sair.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Camera - Menu Translator", frame)
        key = cv2.waitKey(1)

        if key == 27:  # ESC para sair
            break
        elif key == 32:  # SPACE para capturar
            cv2.imwrite(output_path, frame)
            print(f"Imagem salva como {output_path}")
            break

    cap.release()
    cv2.destroyAllWindows()
    return output_path
