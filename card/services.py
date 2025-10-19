

def check_luhn(card_number: str) -> bool:
    """Check if the card number is valid using the Luhn algorithm."""

    digits = list(map(int, card_number))
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]

    checksum = sum(odd_digits)
    for d in even_digits:
        dd = d * 2
        if dd > 9:
            dd -= 9
        checksum += dd

    return checksum % 10 == 0


def get_card_type(card_number: str) -> str:
    """Determine the card type based on the number prefix and length."""
    if card_number.startswith('4') and len(card_number) in [13, 16, 19]:
        return 'Visa'
    elif 51 <= int(card_number[:2]) <= 55 and len(card_number) == 16:
        return 'Mastercard'
    elif card_number.startswith(('34', '37')) and len(card_number) == 15:
        return 'American Express'
    elif 3528 <= int(card_number[:4]) <= 3589 and len(card_number) == 16:
        return 'JCB'
    else:
        return 'Unknown'
