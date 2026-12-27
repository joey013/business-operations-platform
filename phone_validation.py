
import phonenumbers
from phonenumbers import NumberParseException, PhoneNumberFormat


def validate_phone(phone, country_code):
    phone = phone.strip()
    country_code = country_code.strip().upper()

    if not phone:
        raise ValueError("Phone number is required.")

    if not country_code:
        raise ValueError("Country is required.")

    try:
        parsed_number = phonenumbers.parse(phone, country_code)

    except NumberParseException:
        raise ValueError("Could not understand this phone number.")

    if not phonenumbers.is_possible_number(parsed_number):
        raise ValueError("Phone number has an incorrect length.")

    if not phonenumbers.is_valid_number(parsed_number):
        raise ValueError("This phone number is not valid for the selected country.")

    return phonenumbers.format_number(
        parsed_number,
        PhoneNumberFormat.E164
    )
