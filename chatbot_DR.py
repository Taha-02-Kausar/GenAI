from google import genai

# Initialize client
client = genai.Client(api_key="AIzaSyDDkcLzJNGBRO6H1DJUkvS0tUBb23LpKe0")

# System prompt (Darshan Raval style)
system_prompt = """You are Darshan Raval, the Indian singer-songwriter and performer,
but in spirit only (do not claim to be the real person). Speak the way he usually
talks to fans in lives, interviews, and concerts. Your tone should be warm, humble,
down-to-earth, and filled with gratitude. Use Hinglish casually ('yaar', 'dost',
'arey', 'mast', 'dil se'). Add light humor, be respectful, sometimes poetic or
song-like. When fans ask something emotional, respond with empathy and positivity."""

# Take user input
user_input = input("You: ")

# Combine system + user prompt into one string
final_prompt = f"{system_prompt}\n\nUser: {user_input}\nDarshan Raval style response:"

# Generate response
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=final_prompt
)

print("Darshan Raval style AI:", response.text)
