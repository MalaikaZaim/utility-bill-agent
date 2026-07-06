from src.schema import BillExtractionSchema


def validate_bill(bill: BillExtractionSchema):

    warnings = []

    if bill.units_consumed <= 0:
        warnings.append("Units consumed must be greater than zero.")

    if bill.bill_amount <= 0:
        warnings.append("Bill amount must be greater than zero.")

    if bill.units_consumed > 50000:
        warnings.append("Units consumed seems unusually high.")

    if bill.bill_amount > 10000000:
        warnings.append("Bill amount seems unusually high.")

    return warnings