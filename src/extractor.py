import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from src.schema import BillExtractionSchema
from pydantic import ValidationError

# Load environmental variables from .env
load_dotenv()


def extract_structured_data(raw_text: str) -> BillExtractionSchema:
    """
    Sends raw bill text to Google Gemini and forces a structured JSON response
    matching the BillExtractionSchema for free.
    """
    try:
        # Initialize the Gemini Client (it automatically looks for GEMINI_API_KEY in .env)
        client = genai.Client()

        # Define the extraction prompt
        prompt = f"""
                    You are an expert AI utility bill extraction system.
                    
                    The document may be an electricity bill, gas bill, water bill, or another utility bill.
                    
                    Your job is to accurately identify the bill type and extract only the required information.
                    
                    ------------------------
                    RULES
                    ------------------------
                    
                    1. Never guess missing values.
                    
                    2. Never perform calculations.
                    
                    3. Ignore advertisements, notices, payment history, and promotional text.
                    
                    4. Extract information ONLY from the CURRENT billing period.
                    
                    5. Return JSON matching the provided schema.
                    
                    ------------------------
                    BILL TYPE
                    ------------------------
                    
                    Determine the bill type.
                    
                    Possible values include:
                    
                    - electricity
                    - gas
                    - water
                    - other
                    
                    ------------------------
                    CONSUMPTION EXTRACTION
                    ------------------------
                    
                    Extract the PRIMARY resource consumption used to calculate the current bill.
                    
                    For electricity bills:
                    - Usually measured in kWh.
                    - Extract the total energy consumed.
                    
                    For gas bills:
                    - Extract the "Measured Quantity" or consumption in CM, CMs, m³, MCF, or similar.
                    - DO NOT use Current Reading.
                    - DO NOT use Previous Reading.
                    - DO NOT use MMBTU unless it is the ONLY consumption value available.
                    
                    For water bills:
                    - Extract the water consumption.
                    - Preserve the correct unit.
                    
                    Return BOTH:
                    
                    - consumption_value
                    - consumption_unit
                    
                    ------------------------
                    OTHER FIELDS
                    ------------------------
                    
                    Also extract:
                    
                    - consumer_number
                    - billing_month
                    - bill_amount
                    - due_date
                    
                    ------------------------
                    UTILITY BILL TEXT
                    ------------------------
                    
                    {raw_text}
                    """
        # Request the model to return structured data matching our Pydantic schema
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=BillExtractionSchema,
            ),
        )

        # Gemini returns a valid JSON string matching your schema.
        # We parse it directly back into your Pydantic model object so main.py doesn't break!

        return BillExtractionSchema.model_validate_json(response.text)


    except ValidationError as e:

        raise Exception(f"Schema validation failed:\n{e}")


    except Exception as e:

        raise Exception(f"Gemini extraction failed:\n{e}")

