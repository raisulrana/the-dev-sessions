# Decrypt PDFs with Python using pypdf

from pypdf import PdfReader, PdfWriter

# Load the encrypted PDF
reader = PdfReader("protected.pdf")

# Check if the PDF is encrypted
if reader.is_encrypted:
    # Decrypt using the password
    reader.decrypt("123")

# Create a new PDF writer
writer = PdfWriter()

# Copy all pages from the decrypted PDF
for page in reader.pages:
    writer.add_page(page)

# Save the decrypted PDF
with open ("decrypted.pdf", "wb") as output:
    writer.write(output)

print("PDF decrypted successfully!")
