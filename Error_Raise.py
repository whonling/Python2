def get_country_name(number: str) -> str:
    if type(number) != str:
        raise TypeError("Phone number must be a string")

    country_codes = {"+34": "Spain", "+66": "Thailand"}

    code = number[:3]
    if code not in country_codes:
        raise LookupError("Your number doesn't match any country code")

    number_after_code = number[3:]
    if len(number_after_code) != 10:
        raise ValueError("The number after the country code must be exactly 10 digits")

    for digit in number_after_code:
        if digit not in "0123456789":
            raise ValueError("The number after the country code must contain only digits")

    return country_codes[code]


phone_number = input("Enter your phone number: ")

try:
    country = get_country_name(phone_number)
    print(f"Your country is {country}")
except (LookupError, TypeError) as error:
    print(error)
except ValueError as error:
    print(error)