from django import template
from adminpanel.models import Seller

register = template.Library()


@register.filter
def is_low_stock(value):
    try:
        return (
            int(value) <= 5
        )  # Try converting the value to int and check if it's less than or equal to 5
    except (TypeError, ValueError):
        return False  # Return False if value can't be converted to int


@register.filter
def is_out_of_stock(value):
    try:
        return int(value) <= 0  # Try converting value to int and check if it's <= 0
    except (TypeError, ValueError):
        return False  # Return False if value can't be converted to int


@register.filter
def is_seller(username):
    if not username:  # Check if username is empty or None
        return False  # Return False if username is invalid
    return Seller.objects.filter(
        username=username, is_seller=True
    ).exists()  # Check if a seller with the given username exists
