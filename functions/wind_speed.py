import plotly.express as px

# from data.dataframe.today_data import df, today_df, weather_table_today, today_date

from data.dataframe.weather_data import load_weather_df

df = load_weather_df()

fig_wind = px.line(
            df,
            x="time",
            y="wind_m_s",
            title="Windspeed Forecast Over 3 Days",
            markers=True,
            labels={"time": "Time", "wind_m_s": "Windspeed M/S"}
        )

fig_wind.update_xaxes(rangeslider_visible=True)

fig_wind.update_xaxes(
    rangeselector=dict(
        buttons=list([
            dict(count=12, label="12h", step="hour", stepmode="backward"),
            dict(count=1, label="1d", step="day", stepmode="backward"),
            dict(step="all")
        ])
    )
)

fig_wind.update_layout(xaxis_title="Time", yaxis_title="Windspeed M/S")