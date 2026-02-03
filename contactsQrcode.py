import qrcode

# vCard data (contact information)
vcard_data = """BEGIN:VCARD
VERSION:3.0
N:Marika;Assistant;;;
FN:Marika Strano
ORG:Azemar
TITLE:Customer Support
TEL;TYPE=CELL:+255659775889
EMAIL:zanzibar@azemar.com
URL:https://www.azemar.com
END:VCARD
"""

# Create QRCode instance
qr = qrcode.QRCode(
    version=4,
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # IMPORTANT for logo later
    box_size=10,
    border=4,
)

# Add vCard data
qr.add_data(vcard_data)
qr.make(fit=True)

# Create image
img = qr.make_image(fill_color="black", back_color="white")

# Save QR code
img.save("contact_qrcode.png")

# Display QR code
img.show()
