"""
QR Code Generator in Python
Requires: pip install qrcode[pil]
"""

import qrcode
import os

def generate_qr(data: str, filename: str = "qrcode.png"):
    """
    Generates a QR code from the given data and saves it as an image file.
    
    :param data: The text or URL to encode in the QR code.
    :param filename: The output image filename (PNG recommended).
    """
    try:
        if not data.strip():
            raise ValueError("Data for QR code cannot be empty.")

        # Create QR code object with custom settings
        qr = qrcode.QRCode(
            version=1,  # Controls size of the QR code (1 = smallest)
            error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
            box_size=10,  # Size of each box in pixels
            border=4,  # Border thickness
        )
        qr.add_data(data)
        qr.make(fit=True)

        # Generate the image
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image
        img.save(filename)
        print(f"✅ QR code generated and saved as '{filename}'")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    # Ask user for input
    user_data = input("Enter text or URL for QR code: ").strip()
    file_name = input("Enter output filename (default: qrcode.png): ").strip()

    if not file_name:
        file_name = "qrcode.png"
    elif not file_name.lower().endswith(".png"):
        file_name += ".png"

    # Ensure filename is safe
    file_name = os.path.basename(file_name)

    generate_qr(user_data, file_name)
