from pydantic import BaseModel, Field


class BillExtractionSchema(BaseModel):

    bill_type: str = Field(
        description="Type of utility bill. Possible values: electricity, gas, water, or other."
    )

    consumer_number: str = Field(
        description="Consumer ID or Account Number exactly as printed on the bill."
    )

    billing_month: str = Field(
        description="Billing month formatted like 'May-2025'."
    )

    consumption_value: float = Field(
        description="Primary consumption amount for the current billing period."
    )

    consumption_unit: str = Field(
        description="Unit of measurement for the consumption value, for example kWh, CM, m³, MMBTU, litres, gallons."
    )

    bill_amount: float = Field(
        description="Total payable amount."
    )

    due_date: str = Field(
        description="Bill due date."
    )