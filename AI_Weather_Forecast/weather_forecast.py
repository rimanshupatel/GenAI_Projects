import streamlit as st
import requests
import os 
from ai_weather import generate_weather_insight


st.set_page_config(page_title="AI Weather Assistant", layout="centered")
    page_title="Weather Forecast App",
    page_icon="🌦️",
    layout="centered"
)

st.markdown(
    """
    <h1 style='text-align: center; color: #4CAF50;'>
        🌦️ Weather Forecast Dashboard
    </h1>
    <p style='text-align: center; color: gray;'>
        Enter your city to get live weather data
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

city = st.text_input("🏙️ Enter City Name", placeholder="e.g. Patna, Delhi, London")

API_KEY=os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

if st.button("Get Weather 🚀"):
     if city:
        
        with st.spinner("Fetching Weather Data...."):
            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }
            
            response = requests.get(BASE_URL, params=params)
            
            data = response.json()
            if response.status_code == 200:
                
                st.success(f"Weather for {data['name']}")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("🌡️ Temperature", f"{data['main']['temp']} °C")

                with col2:
                    st.metric("💧 Humidity", f"{data['main']['humidity']} %")

                with col3:
                    st.metric("🌬️ Wind Speed", f"{data['wind']['speed']} m/s")

                st.divider()
                
                st.markdown("### 🌤️ Condition")
                st.subheader(data["weather"][0]["description"].title())
                
                                # Emoji logic
                weather_main = data["weather"][0]["main"].lower()

                if "clear" in weather_main:
                    st.markdown("☀️ Clear Sky")
                elif "cloud" in weather_main:
                    st.markdown("☁️ Cloudy")
                elif "rain" in weather_main:
                    st.markdown("🌧️ Rainy")
                elif "storm" in weather_main:
                    st.markdown("⛈️ Stormy")
                else:
                    st.markdown("🌍 Normal Weather")

                st.divider()
                
                                # Extra info card
                st.info(f"""
                📍 City: {data['name']}  
                🌡️ Feels like: {data['main']['feels_like']} °C  
                📊 Pressure: {data['main']['pressure']} hPa
                """)
                
            else:
                 st.error("❌ City not found. Try again!")

     else:
        st.warning("⚠️ Please enter a city name")