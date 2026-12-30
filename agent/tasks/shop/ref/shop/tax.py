from .money import round_money

VAT_RATE = 0.2


def vat(amount):
    return round_money(amount * VAT_RATE)
