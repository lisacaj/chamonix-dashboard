import requests
import json
import streamlit as st

#API_KEY = "46e74f3b2b0b4d26bcc123840250708"
API_KEY = st.secrets["WEATHER_API_KEY"]
CITY = "Chamonix"

def get_weather_data(days=3):
    url = f"https://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={CITY}&days={days}&aqi=no&alerts=no"
    response = requests.get(url)
    return response.json()


# Step 1: Get the raw data
data = get_weather_data()

# Review the json file to see what data is beeing cellected with the API:
print(json.dumps(data, indent=2)) # indent makes the output readable

# Data points I am interested in for the app are:
# "time"
# "temp_c"
# "wind_kph"
# "wind_dir"
# "snow_cm"
# "cloud"
# "will_it_rain"
# "chance_of_rain"
# "will_it_snow"
# "chance_of_snow"
# "vis_km"


# Step 2: Create the DataFrame
#df = create_temperature_df(data)

# Step 3: Review the data
#print(df)