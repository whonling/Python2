def get_country_name(number: str) -> str:
    assert type(number) == str, "Phone number must be a string"

    country_codes = {"+34": "Spain", "+66": "Thailand"}

    code = number[:3]
    assert code in country_codes, "Number must start with +34 or +66"

    number_after_code = number[3:]
    assert len(number_after_code) == 10, "There must be exactly 10 digits after the country code"

    for digit in number_after_code:
        assert digit in "0123456789", "Phone number must contain digits only"

    return country_codes[code]


phone_number = input("Enter your phone number: ")

try:
    country = get_country_name(phone_number)
    print(f"Your country is {country}")
except AssertionError as error:
    print(error)