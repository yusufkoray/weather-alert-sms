import requests
import os
from twilio.rest import Client
import time

account_sid = os.environ["TWILIO_ACCOUNT_SID"]
auth_token = os.environ["TWILIO_AUTH_TOKEN"]
client = Client(account_sid, auth_token)

def send_message(message_to_send):
    message = client.messages.create(
        body=f"{message_to_send}",
        from_="+18584223619", # use your twilio number which you  created before
        to="**************"#use phone number you want to send...
    )


parameters={
    "lat" : "36.9863599",
    "lon" : "35.3252861",
    "appid" :"fbface564d5591fbf286daad81522d0a",
    "cnt" : 8
 }

response=requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameters)
#not accept if https :// isn't there!
response.raise_for_status()
data=response.json()
print(data)

id_desc={}
condition_code=[]
weather_description=[]

data_list=data["list"]
for item in data_list:  # data["list"] inside every forecast
    if item["main"]["feels_like"] > 313.23 -273.15: # Kelvin to celcius(40)
        time.sleep(10800) # API works once in  3 hours
        send_message("The weather is so hot! Don't go out. Stay at home!")
