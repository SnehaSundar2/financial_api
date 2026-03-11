def validate_invoice(items, total):

    calculated = sum(item["price"] * item["qty"] for item in items)

    if calculated == total:
        return "Valid Invoice"
    else:
        return "Calculation Error"