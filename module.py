import os, io
from google import genai
from dotenv import load_dotenv
from gtts import gTTS;


#load env file here
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=my_api_key)


def note_generator(images):
    prompt = """Summarize the picture in note formate at max 100 words, 
    Make sure add necessary markdown to differentiate different section"""
    res = client.models.generate_content(
        model= "gemini-3-flash-preview",
        contents=[images, prompt]
    )

    return res.text;


def audio_transcription(text):
    speech = gTTS(text,lang="en", slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generating(images, difficulty):
    prompt = f"Generate a 3 quizzes based on {difficulty}. Make sure add markdown to differentiate the different and Add correct answer"
    res = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt]
    )
    return res.text;
