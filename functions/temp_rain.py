import plotly.graph_objects as go

#from data.dataframe.today_data import df
from data.dataframe.weather_data import load_weather_df

df = load_weather_df()

fig_temp_rain = go.Figure()

fig_temp_rain.add_trace(go.Scatter(
    x=df["time"], 
    y=df["temp_c"],
    mode="lines+markers",
    name="Temperature (°C)",
    yaxis="y1"
))

fig_temp_rain.add_trace(go.Bar(
    x=df["time"], 
    y=df["precip_mm"],
    name="Rainfall (mm)",
    yaxis="y2",
    opacity=0.6
))

fig_temp_rain.add_trace(go.Scatter(
    x=df["time"], 
    y = [df["temp_c"].mean()] * len(df), 
    mode="lines",
    name="Average Temperature",
    yaxis="y1",
    line=dict(dash="dash", color="red"),
    opacity=0.7
))

fig_temp_rain.add_trace(go.Scatter(
    x=df["time"], 
    y = [df["precip_mm"].mean()] * len(df),  
    mode="lines",
    name="Average Rainfall",
    yaxis="y1",
    line=dict(dash="dash", color="green"),
    opacity=0.7
))

fig_temp_rain.update_layout(
    title="Temperature and Rainfall",
    xaxis_title="Time",
    yaxis=dict(title="Temperature (°C)", side="left"),
    yaxis2=dict(title="Rainfall (mm)", overlaying="y", side="right"),
    barmode="overlay",
    hovermode="x unified",
    width=800, height=450
)