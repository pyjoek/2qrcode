import qrcode

# Create a QRCode instance
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

data = input("Link: ")
# Data to encode
# data = "https://drive.google.com/file/d/1-Hn5iXfIsALoijF8RfgzQnQvdy86HeNo/view?usp=sharing"

# Add data to the QRCode instance
qr.add_data(data)
qr.make(fit=True)

# Create an image from the QRCode instance
img = qr.make_image(fill_color="black", back_color="white")

file_name = input("Output File name: ")
# Save the image
img.save(f"{file_name}.png")

# Optionally, display the image
img.show()
