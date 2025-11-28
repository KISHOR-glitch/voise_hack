"""
QR Code Generation Utility for Medical Profiles
"""
import qrcode
from io import BytesIO
from django.core.files.base import ContentFile
import os


def generate_qr_code(token, url):
    """
    Generate QR code image for a medical profile URL.
    
    Args:
        token (str): The unique token for the profile
        url (str): The absolute URL to encode in the QR code
    
    Returns:
        ContentFile: Django ContentFile object containing the QR image
    """
    try:
        # Create QR code instance
        qr = qrcode.QRCode(
            version=1,  # Controls the size of the QR code
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        # Add data to QR code
        qr.add_data(url)
        qr.make(fit=True)
        
        # Create image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save to BytesIO buffer
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        
        # Create content file
        file_name = f'qr_{token}.png'
        file_content = ContentFile(buffer.getvalue(), name=file_name)
        
        return file_content
    
    except Exception as e:
        print(f"Error generating QR code: {e}")
        return None
