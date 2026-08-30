import os
import qrcode

def main():
    url = input("Digite a URL para gerar o QrCode: ")

    if not url or not url.strip():
        print("A url está inválida...")
        return

    try:
        # Configuração do QR Code (ERROR_CORRECT_Q equivale ao nível Q no C# e Java)
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_Q,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)

        # Gera a imagem em formato PIL
        img = qr.make_image(fill_color="black", back_color="white")

        # Obtém o caminho da Área de Trabalho do usuário
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        file_path = os.path.join(desktop_path, "qrCode.png")

        # Salva o arquivo em disco
        img.save(file_path)

        print(f"QrCode gerado com sucesso no diretorio: {file_path}")

    except Exception as e:
        print(f"Aconteceu um erro ao gerar um QrCode: {e}")

if __name__ == "__main__":
    main()