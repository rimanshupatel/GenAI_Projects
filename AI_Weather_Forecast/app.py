import streamlit as st
import requests
import os
from ai_weather import generate_weather_insight

st.set_page_config(
    page_title="AI Weather Assistant",
    layout="centered"
)

# ---------------- PREMIUM HEADER ----------------
st.markdown("""
<style>
.main-title {
    text-align:center;
    font-size:40px;
    font-weight:700;
    background: linear-gradient(90deg,#4CAF50,#00C6FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.sub {
    text-align:center;
    color:gray;
    margin-bottom:20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🌦️ AI Weather Assistant</div>', unsafe_allow_html=True)
st.markdown('<p class="sub">Ask: "Should I go out in Patna today?"</p>', unsafe_allow_html=True)

# ---------------- CITY INPUT ----------------
city = st.text_input("🏙️ Enter City", placeholder="Patna, Delhi, London")

API_KEY = os.getenv("OPENWEATHER_API_KEY")

# store session state for chat
if "weather_data" not in st.session_state:
    st.session_state.weather_data = None

if st.button("Get Weather 🚀") and city:

    with st.spinner("Fetching weather... 🌍"):

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        res = requests.get(url).json()

        if res.get("cod") == 200:

            st.session_state.weather_data = {
                "city": city,
                "temp": res["main"]["temp"],
                "humidity": res["main"]["humidity"],
                "wind": res["wind"]["speed"],
                "condition": res["weather"][0]["description"]
            }

            st.success(f"Weather loaded for {city}")

        else:
            st.error("City not found!")

# ---------------- WEATHER UI ----------------
data = st.session_state.weather_data

if data:

    st.divider()

    st.subheader(f"📍 {data['city']} Weather")

    col1, col2, col3 = st.columns(3)

    col1.metric("🌡️ Temp", f"{data['temp']} °C")
    col2.metric("💧 Humidity", f"{data['humidity']} %")
    col3.metric("🌬️ Wind", f"{data['wind']} m/s")

    # ---------------- AI INSIGHT ----------------
    st.divider()
    st.subheader("🤖 AI Weather Insight")

    ai_result = generate_weather_insight(data, data["city"])

    st.write("### 🧠 Summary")
    st.write(ai_result.summary)

    st.write("### 🎯 Recommendation")
    st.write(ai_result.outdoor_recommendation)

    st.write("### 🏃 Activities")
    st.write(ai_result.activities)

    st.write("### ⚠️ Safety Advice")
    st.write(ai_result.safety_advice)

    st.success(ai_result.friendly_tip)

    # ---------------- CHAT SECTION ----------------
    st.divider()
    st.subheader("💬 Ask AI Weather Assistant")

    user_question = st.text_input("Ask something like: Should I go out today?")

    if st.button("Ask AI 🤖") and user_question:

        chat_prompt = f"""
You are a weather assistant.

City: {data['city']}
Weather: {data['temp']}°C, {data['humidity']}% humidity, {data['condition']}

User question: {user_question}

Give a short, clear answer.
"""

        from langchain_groq import ChatGroq
        import os

        llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY"),
            temperature=0
        )

        response = llm.invoke(chat_prompt)

        st.info(response.content)