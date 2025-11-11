import pandas as pd

from data.dataframe.weather_data import load_weather_df
from data.dataframe.today_data import get_today_df

df = load_weather_df()
today_df = get_today_df(df)    

def build_weather_table_today(today_df):
    """
    Create the formatted table used in your UI.
    Safe against missing columns and avoids chained assignment.
    """
    # columns you want (in this order), but only keep those that exist
    wanted = ["time", "temp_c", "wind_m_s", "wind_dir", "precip_mm", "weather"]
    cols = [c for c in wanted if c in today_df.columns]
    table = today_df.loc[:, cols].copy()

    # Rename (only for columns that exist)
    rename_map = {
        "time": "Time",
        "temp_c": "Temperature C",
        "wind_dir": "Wind Direction",
        "precip_mm": "Rainfall mm",
        "weather": "Weather",
        "wind_m_s": "Windspeed M/S",
    }
    table = table.rename(columns={k: v for k, v in rename_map.items() if k in table.columns})

    # Format time -> string column (no chained assignment)
    if "Time" in table.columns:
        # keep timezone if present, but format to a readable string
        table["Time"] = pd.to_datetime(table["Time"]).dt.strftime("%Y-%m-%d %H:%M")

    # Set index cleanly (only if Time exists)
    if "Time" in table.columns:
        table = table.set_index("Time")

    return table


weather_table_today = build_weather_table_today(today_df)
