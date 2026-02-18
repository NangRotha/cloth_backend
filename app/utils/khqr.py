import qrcode
import uuid
from datetime import datetime
from typing import Optional
import os

class KHQRGenerator:
    """KHQR code generator for Cambodian payments"""
    
    def __init__(self):
        self.merchant_id = "your-merchant-id"  # Replace with actual merchant ID
        self.merchant_name = "Cloth Store"
        
    def generate_khqr_payload(self, amount: float, order_id: int, user_id: int) -> str:
        """Generate KHQR payload for payment"""
        # This is a simplified KHQR payload structure
        # In production, you would use the actual KHQR format specification
        transaction_id = str(uuid.uuid4())
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        
        # Simplified KHQR payload (actual format would be more complex)
        payload = f"KHQR|{self.merchant_id}|{self.merchant_name}|{amount}|{order_id}|{transaction_id}|{timestamp}"
        
        return payload
    
    def generate_qr_code(self, payload: str) -> str:
        """Generate QR code image from payload and save it"""
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(payload)
        qr.make(fit=True)
        
        # Create QR code image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save QR code image
        filename = f"khqr_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = f"static/qr_codes/{filename}"
        
        # Create directory if it doesn't exist
        os.makedirs("static/qr_codes", exist_ok=True)
        
        img.save(filepath)
        return filepath

# Global instance
khqr_generator = KHQRGenerator()

def generate_khqr_qr_code(amount: float, order_id: int, user_id: int) -> dict:
    """Generate KHQR QR code for payment"""
    try:
        # Generate KHQR payload
        payload = khqr_generator.generate_khqr_payload(amount, order_id, user_id)
        
        # Generate QR code image
        qr_code_path = khqr_generator.generate_qr_code(payload)
        
        return {
            "success": True,
            "khqr_data": payload,
            "qr_code_url": qr_code_path,
            "transaction_id": payload.split("|")[4] if "|" in payload else None
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to generate KHQR QR code: {str(e)}"
        }

def verify_khqr_payment(transaction_id: str) -> dict:
    """Verify KHQR payment status (mock implementation)"""
    # In production, this would call the actual KHQR API
    # For now, we'll simulate a successful payment
    return {
        "success": True,
        "status": "paid",
        "amount": None,  # Would be returned by actual API
        "transaction_id": transaction_id
    }
