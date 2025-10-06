import phonenumbers
from phonenumbers import timezone, carrier, geocoder

# Input from user
number = input("Enter phone number with country code (e.g., +919876543210): ")

# Parse the number
phone = phonenumbers.parse(number)

# Get details
time_zones = timezone.time_zones_for_number(phone)
service_provider = carrier.name_for_number(phone, 'en')
region = geocoder.description_for_number(phone, 'en')

# Print information
print("\n--- Phone Number Details ---")
print(f"Country Code: {phone.country_code}")
print(f"National Number: {phone.national_number}")
print(f"Time Zone(s): {time_zones}")
print(f"Carrier: {service_provider}")
print(f"Region: {region}")
