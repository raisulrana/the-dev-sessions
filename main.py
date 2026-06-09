# Password Protect a PDF with Python using pypdf

from pypdf import PdfReader, PdfWriter

# Open the PDF file we want to protect
reader = PdfReader("merged.pdf")

# Create a new PDF writer object
writer = PdfWriter()

# Go through every page in the PDF one by one
for page in reader.pages:
    writer.add_page(page)

# Add a password to the new PDF
writer.encrypt("123")

# Create a brand new PDF file
with open("protected.pdf", "wb") as output:
    writer.write(output)

# Optional: Show a success message
print("PDF has been password protected successfully!")