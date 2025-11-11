import pandas as pd

def weather_comment(df):
    if df["cloud"] <= 20:
        return "Sunny"
    elif df["cloud"] <= 60:
        return "Partly Clody"
    elif df["cloud"] > 60 and df["will_it_rain"] == 1:
        return "Rain"
    elif df["cloud"] > 60 and df["will_it_snow"] == 1:
        return "Snow"
    else:
        return "Cloudy"
    
def today_weather_sum(df):
    todays_weather = df["weather"].value_counts().index[0]
    return todays_weather

def check_winter():
    current_month = pd.Timestamp.now().date().month
    if current_month > 4 and current_month <= 11:
        return "summer"
    else:
        return "winter"

def wind_check_night(df):
    wind = df.loc[df.index < 5, "wind_dir"].value_counts().index[0]
    return wind

def visibility_check_day(df):
    # check average visibility betwen 08-12
    avg_vis = df.loc[(df.index > 3) & (df.index < 7), "vis_km"].mean()
    return avg_vis

def cloud_check(df):
    # check average visibility betwen 08-12
    avg_cloud = df.loc[(df.index > 3) & (df.index < 7), "cloud"].mean()
    return avg_cloud

def best_ski_area(df):
    is_winter = check_winter() == "winter"

    # Average temperature day and night
    # avg_temp_night = df.loc[df.index < 5, "temp_c"].mean()
    avg_temp_day = df.loc[(df.index > 3) & (df.index < 7), "temp_c"].mean()

    # Weather checks 
    # wind_night = wind_check_night(df)
    # visibility_day = visibility_check_day(df)
    cloud = cloud_check(df)
    snow_night = df.loc[df.index < 5, "snow_cm"].sum()
    wind_day = df.loc[(df.index > 3) & (df.index < 7), "wind_m_s"].mean()
    is_sun = df.loc[(df.index > 3) & (df.index < 7), "weather"].value_counts().index[0] == "Sunny"
    
    while is_winter:

        if avg_temp_day < -15:
            return("Les Houches")
        elif wind_day >= 8:
            return("Les Houches")
        elif cloud > 80:
            return("Les Houches, Le Tour")
        elif snow_night > 5 and wind_day < 5 and is_sun:
            return("Brevant, Flegere, Grands Montets, Aguille du Midi")
        elif snow_night > 5:
            return("Grands Montets, Aguille Du Midi")   
        else:
            return("Do not know")
        break

    while not is_winter:
        return("It's summer, go for a hike")
        break 






    