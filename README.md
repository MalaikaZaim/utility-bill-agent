# 📄 Utility Bill Data Extraction Agent

An AI-powered utility bill extraction agent that automatically extracts structured information from utility bill PDFs using Google Gemini.

The project currently supports text-based PDF bills (not scanned images) and extracts structured data in JSON format.

---

## ✨ Features

- Extracts data from utility bill PDFs
- Uses Google Gemini 2.5 Flash for intelligent information extraction
- Returns structured JSON using Pydantic schema validation
- Supports multiple utility bill types:
  - ⚡ Electricity Bills
  - 🔥 Gas Bills
  - 💧 Water Bills (can be added easily)
- Saves extracted results as JSON
- Validates extracted data
- Easily extendable for future AI agents

---

## 📁 Project Structure

```
bill-agent/
│
├── bills/
│   ├── sample_bill.pdf
│
├── output/
│   ├── extracted_bill.json
│   └── raw_text.txt
│
├── src/
│   ├── extractor.py
│   ├── pdf_loader.py
│   ├── schema.py
│   └── validator.py
│
├── .env
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project folder

```bash
cd bill-agent
```

Install all required dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Key Setup

Create a `.env` file in the project root.

Add your Gemini API key:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

You can obtain a free API key from Google AI Studio.

---

## 📂 Adding Bills

Place your utility bill PDF inside the `bills` folder.

Example:

```
bills/
    KEMAY.pdf
```

Only **text-based PDFs** are currently supported.

Scanned PDFs or image-only PDFs will not work.

---

## ▶ Running the Project

Open `main.py`.

Locate this line:

```python
pdf_path = "bills/KEMAY.pdf"
```

Replace the filename with the name of your own PDF.

Example:

```python
pdf_path = "bills/my_bill.pdf"
```

Then run:

```bash
python main.py
```

---

## 📤 Example Output

```json
{
    "bill_type": "electricity",
    "consumer_number": "AL142993",
    "billing_month": "Jul-2025",
    "consumption_value": 529,
    "consumption_unit": "kWh",
    "bill_amount": 24996,
    "due_date": "23-Jul-2025"
}
```

---

## ⚠ Current Limitations

- Supports only text-based PDFs.
- Scanned/image PDFs are not yet supported.
- Bill type detection currently relies on the LLM.
- Some utility providers may use different layouts requiring prompt adjustments.

---

## 🔮 Future Improvements

- OCR support for scanned bills
- Automatic bill type detection
- Multi-agent workflow
- Carbon emission estimation
- Batch processing of multiple bills
- Streamlit web interface
- API deployment

---

## 🛠 Technologies Used

- Python
- Google Gemini 2.5 Flash
- Pydantic
- pdfplumber
- python-dotenv
- Rich

---

## 👩‍💻 Author

**Malaika Zaim**

Built as part of an AI Research & Development internship project exploring Agentic AI and LLM-powered document understanding.
