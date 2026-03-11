import pytesseract
from pdf2image import convert_from_path
import re

# Main function called from app.py
def extract_data(file_path):

    images = convert_from_path(file_path)

    text = ""

    # Convert all pages to text
    for img in images:
        page_text = pytesseract.image_to_string(img)
        text += page_text + "\n"

    # Extract invoice information
    invoice_details = extract_invoice_details(text)

    # Add raw text if needed
    result = {
        "invoice_data": invoice_details,
        "raw_text": text
    }

    return result


# Function to extract invoice fields
def extract_invoice_details(text):

    # Find invoice total
    total = re.findall(r"Total\s*\$?(\d+)", text, re.IGNORECASE)

    # Find invoice number
    invoice_no = re.findall(r"Invoice\s*#?\s*:? (\w+)", text, re.IGNORECASE)

    # Find date
    date = re.findall(r"\d{2}/\d{2}/\d{4}", text)

    invoice = {
        "invoice_number": invoice_no[0] if invoice_no else "Not Found",
        "invoice_total": total[0] if total else "Not Found",
        "invoice_date": date[0] if date else "Not Found"
    }

    return invoice