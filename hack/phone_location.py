import phonenumbers
from phonenumbers import geocoder

phone_number1 = phonenumbers.parse("+50431236032")

print(geocoder.description_for_number(phone_number1, 'en'))