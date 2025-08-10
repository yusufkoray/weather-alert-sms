## Weather Alert Notification
##
## This Python script fetches weather forecast data from the OpenWeatherMap API for a specific location.
## If the "feels like" temperature exceeds 40°C, it sends an SMS alert via Twilio to warn the user to stay at home due to the hot weather.
##
## Features
## - Uses OpenWeatherMap's 3-hour forecast API
## - Sends SMS alerts using Twilio when temperature thresholds are met
## - Automatically checks temperature every 3 hours
##
## Requirements
## - Python 3.x
## - requests library (pip install requests)
## - twilio library (pip install twilio)
## - Twilio account with a valid phone number
## - OpenWeatherMap API key
##
## Environment Variables
## Set the following environment variables for Twilio authentication:
## - TWILIO_ACCOUNT_SID
## - TWILIO_AUTH_TOKEN
##
## Usage
## 1. Clone the repository.
## 2. Set your environment variables for Twilio.
## 3. Replace the phone numbers in the script (from_ and to) with your Twilio number and the recipient number.
## 4. Run the script.
##
##     python weather_alert.py
##
## Notes
## - The script uses Kelvin to Celsius conversion internally.
## - The script pauses for 3 hours (time.sleep(10800)) between checks to respect API limits.
## - Make sure to use valid API keys and phone numbers.
