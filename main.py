import os


from src.pdf_loader import extract_text_from_pdf
from src.extractor import extract_structured_data
from src.validator import validate_bill
from rich import print# Optional: makes terminal output look beautifully formatted

def main():
    # 1. Load your local bill PDF file
    pdf_path = "bills/KEJULY.pdf"

    print("[bold blue]Step 1:[/bold blue] Extracting raw text from PDF...")
    text = extract_text_from_pdf(pdf_path)

    os.makedirs("output", exist_ok=True)

    with open("output/raw_text.txt", "w", encoding="utf-8") as file:
        file.write(text)

    if not text.strip():
        print("[bold red]Error:[/bold red] Extracted text is empty. Is the PDF a scanned image?")
        return

    # 2. Extract structured JSON using the LLM
    print("[bold blue]Step 2:[/bold blue] Sending data to LLM for structured extraction...")
    try:
        structured_data = extract_structured_data(text)

        os.makedirs("output", exist_ok=True)

        with open("output/extracted_bill.json", "w") as file:
            file.write(structured_data.model_dump_json(indent=4))


        print("\n[bold green]🎯 SUCCESS! EXTRACTED DATA STRUCTURALLY:[/bold green]")
        # dump_json() prints out a beautifully formatted JSON string
        print(structured_data.model_dump_json(indent=4))

        # You can now easily access data fields programmatically:
        # print(f"Units used for the carbon calculation: {structured_data.units_consumed}")
        warnings = validate_bill(structured_data)

        if warnings:
            print("\n⚠ Validation Warnings")

            for warning in warnings:
                print("-", warning)

    except Exception as e:
        print(f"[bold red]An error occurred during extraction:[/bold red] {e}")



if __name__ == "__main__":
    main()