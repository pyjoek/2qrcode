from PIL import Image, ImageDraw
import qrcode

url = "https://azizsafaritours.com/"
logo_path = "/mnt/data/logo.webp"
output_path = "/mnt/data/aziz_safari_tours_qr_with_logo.png"

# Load the supplied logo and preserve transparency where available.
logo = Image.open(logo_path).convert("RGBA")

# Create a high-error-correction QR code so it can tolerate a small center logo.
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=16,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
qr_w, qr_h = qr_img.size

# Keep the logo compact to protect scan reliability.
logo_max = int(qr_w * 0.17)
logo.thumbnail((logo_max, logo_max), Image.Resampling.LANCZOS)

# Add a white rounded-square backing so the logo is clear against the QR modules.
pad = max(12, int(qr_w * 0.012))
badge_w = logo.width + 2 * pad
badge_h = logo.height + 2 * pad
badge = Image.new("RGBA", (badge_w, badge_h), (255, 255, 255, 0))
draw = ImageDraw.Draw(badge)
draw.rounded_rectangle(
    (0, 0, badge_w - 1, badge_h - 1),
    radius=max(12, int(qr_w * 0.018)),
    fill=(255, 255, 255, 255),
)
badge.alpha_composite(
    logo,
    ((badge_w - logo.width) // 2, (badge_h - logo.height) // 2),
)

# Center the badge on the QR code.
x = (qr_w - badge_w) // 2
y = (qr_h - badge_h) // 2
qr_img.paste(badge.convert("RGB"), (x, y))

# Export at print-friendly resolution.
qr_img.save(output_path, dpi=(300, 300), optimize=True)

print(f"Created: {output_path}")
print(f"QR image size: {qr_w} x {qr_h} pixels")
