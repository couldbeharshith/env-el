"""LLM explanation using Groq."""

from groq import Groq
from config import GROQ_API_KEY


def get_llm_explanation(top_choice: str, features: dict, scores: dict) -> str:
    """Generate explanation from Groq LLM."""
    if not GROQ_API_KEY:
        return get_fallback_explanation(top_choice, features, scores)
    
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        prompt = f"""Write ONE or TWO short sentence explaining why {top_choice} energy is suitable for this location.

Location data:
- Solar Irradiance: {features['solar_irradiance']} kWh/m²/day
- Wind Speed: {features['wind_speed']} m/s
- Temperature: {features['temperature']}°C
- Cloud Cover: {features['cloud_proxy']} mm

Be positive, direct, and conversational. Focus only on why {top_choice} works well here.
Keep it atleast 30 words and under 60 words.

Example: "Strong solar irradiance and low cloud cover make this location ideal for solar panels and ..."
"""
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.3-70b-versatile",
            max_tokens=60,
            temperature=0.7,
        )
        
        explanation = chat_completion.choices[0].message.content.strip()
        # Remove quotes if LLM adds them
        explanation = explanation.strip('"').strip("'")
        return explanation
    
    except Exception as e:
        print(f"LLM error: {e}")
        return get_fallback_explanation(top_choice, features, scores)


def get_fallback_explanation(top_choice: str, features: dict, scores: dict) -> str:
    """Fallback explanation."""
    if top_choice == "Solar":
        return f"Strong solar irradiance of {features['solar_irradiance']} kWh/m²/day makes solar panels highly effective here."
    else:
        return f"Excellent wind speeds of {features['wind_speed']} m/s make wind turbines a great choice for this location."
