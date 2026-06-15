import os
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

class WeatherInsights(BaseModel):
    summary: str
    outdoor_recommendation: str
    activities: str
    safety_advice: str
    friendly_tip: str
    
    
llm = ChatGroq(
model="llama-3.3-70b-versatile",
api_key=os.getenv("GROQ_API_KEY"),
temperature=0
)
    
structured_llm = llm.with_structured_output(WeatherInsights)
prompt = ChatPromptTemplate.from_template(
        """
Analyze weather data:

City: {city}
Temperature: {temp}°C
Humidity: {humidity}%
Wind: {wind} m/s
Condition: {condition}

Return a weather analysis.
""" 
)
    
chain = prompt | structured_llm
    
def generate_weather_insight(weather_data, city):
    result = chain.invoke(
        {
            "city": city,
            "temp": weather_data["temp"],
            "humidity": weather_data["humidity"],
            "wind": weather_data["wind"],
            "condition": weather_data["condition"],
        }
    )

    return result