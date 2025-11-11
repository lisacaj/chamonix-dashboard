# IMPORT NECESSARY LIBRARIES
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd

# IMPORT DATA
# Read the data, do not import it 
from data.dataframe.today_data import get_today_df
from data.dataframe.weather_table import build_weather_table_today
from data.dataframe.weather_data import load_weather_df
from data.api.avalanche_alerts import fetch_current_conditions
from data.dataframe.ski_areas import AREAS

# IMPORT FUNCTIONS
from functions.temp_rain import fig_temp_rain
from functions.wind_speed import fig_wind
from functions.models import today_weather_sum, best_ski_area, check_winter

#Load dataframe 
df = load_weather_df()
today_df = get_today_df(df)
weather_table_today = build_weather_table_today(today_df)
today_date = pd.Timestamp.now().date()

# SET UP LAYOUT OF DASHBOARD
st.set_page_config(page_title="CHAMONIX", layout="wide")
st.title("CHAMONIX")

# Creating tabs for dashboard
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Overview", "Weather","Webcams", "Avalanche", "Ski Areas"])

with tab1:
    max_temp_today = today_df['temp_c'].max()
    weather_today = today_weather_sum(today_df)
    recommended_ski_area = best_ski_area(today_df)
    winter = check_winter()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        # TODAYS DATE
         st.markdown(
            f"<h1 style='text-align: left; font-size:20px;'>{today_date.strftime('%d %B %Y')}</h1>",
            unsafe_allow_html=True
        )

    with col2:
        # TODAYS TEMP
        st.markdown(
            f"<h1 style='text-align: left; font-size:20px;'>Highest Temperature Today: \n{max_temp_today} C</h1>",
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"<h1 style='text-align: left; font-size:20px;'>Today it will mainly be: \n{weather_today} </h1>",
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            f"<h1 style='text-align: left; font-size:20px;'>Best area to ski today: {recommended_ski_area} </h1>",
            unsafe_allow_html=True
        )


    st.markdown("---")  # Optional horizontal rule

    

with tab2:
    st.subheader("Weather")

    # TEMPERATURE AND RAINFALL COMING 3 DAYS: 
    st.plotly_chart(fig_temp_rain, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:

        # WIND SPEED  
        st.plotly_chart(fig_wind, use_container_width=True)
    

    with col2:

        # Weather table for today
        st.markdown("#### Detailed Weather")

        styled_df = (
            weather_table_today.style
            .format(precision=1)
            .set_properties(**{
                "background-color": "white",
                "color": "black",
                "border": "1px solid blue",
                "font-size": "14px",
                "padding": "10px",
            }))

        st.data_editor(styled_df, use_container_width=True, disabled=True)

        st.download_button(
            "Download CSV",
            data=weather_table_today.to_csv(index=False).encode("utf-8"),
            file_name="weather_filtered.csv",
            mime="text/csv")


with tab3:
    st.subheader("Webcams")

    col1, col2 = st.columns(2)

    with col1:
        # AIGUILLE DU MIDI 
        st.markdown("#### 🗻 Aiguille du Midi – Live Webcam")

        components.iframe(
        "https://www.seechamonix.com/webcams/aiguille-du-midi-mont-blanc-webcam-695252",
        height=400, width=600
        )

        st.markdown("#### 🗻 Grand Montets – Live Webcam")

        components.iframe(
        "https://www.seechamonix.com/webcams/grands-montets-lognan",
        height=400, width=600
        )

    with col2:
        # FLEGERE
        st.markdown("#### 🗻 Flegere – Live Webcam")

        components.iframe(
            "https://www.seechamonix.com/webcams/flegere",
            height=400, width=600
        )

        # CHAMONIX VALLEY
        st.markdown("#### 🗻 Chamonix Valley – Live Webcam")

        components.iframe(
            "https://www.seechamonix.com/webcams/mont-blanc-valley",
            height=400, width=600
        )

with tab4: 

    # CURRENT AVALANCHE RISK 
    st.subheader("Current Conditions")
    try:
        no_alert, no_avalanches_10d = fetch_current_conditions()

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Alerts", "No alerts" if no_alert else "Alert active")
        with col2:
            st.metric("Avalanches (10 days)", 
                  "None" if no_avalanches_10d else "Reported")

        st.link_button("Source: Data Avalanche", "https://www.data-avalanche.org/now")
         
    except Exception as e:
        st.error(f"Could not fetch current conditions: {e}")

    st.markdown("---")  

    # AVALANCHE RISK INFORMATION 
    st.subheader("Avalanche danger : 6 criteria to take into account")
    col1, col2, col3, col4, col5, col6 = st.columns(6)

    with col1:

        st.image(
        "https://www.data-avalanche.org/public/images/danger-criteria1.svg",
        caption="Avalanche Bulletin Risk",
        use_container_width=True
        )

    with col2: 

        st.image(
        "https://www.data-avalanche.org/public/images/danger-criteria2.svg",
        caption="Slopes Steeper Than 30",
        use_container_width=True
        )

    with col3:

        st.image(
        "https://www.data-avalanche.org/public/images/danger-criteria3.svg",
        caption="Recent Avalanches Observed",
        use_container_width=True
        )

    with col4:

        st.image(
        "https://www.data-avalanche.org/public/images/danger-criteria4.svg",
        caption="Temperature Increase, Snow Thawing",
        use_container_width=True
        )

    with col5:

        st.image(
        "https://www.data-avalanche.org/public/images/danger-criteria5.svg",
        caption="New Overloading, accumulation due to wind/snow",
        use_container_width=True
        )
    
    with col6:

        st.image(
        "https://www.data-avalanche.org/public/images/danger-criteria6.svg",
        caption="A Possible Burried Weak Layer",
        use_container_width=True
        )

with tab5: 
    

    col1, col2 = st.columns([3, 1])

    with col1:

        st.markdown("#### Information About Ski Ares") 
        st.markdown("")
        st.markdown("")

        st.image(
        "https://www.chamonix.net/sites/default/files/nodeimages/chamonix-piste-map.jpg",
        use_container_width=True
        )
        

    with col2:

        # UI
        #st.markdown("<h2 style='font-size:28px;'>Choose a ski area</h2>", unsafe_allow_html=True)

        area = st.selectbox(
            "",
            options=list(AREAS.keys()),
            index=0,
            help="Switch areas to see different info."
        )
        
        st.write(AREAS[area]["text"])



    


