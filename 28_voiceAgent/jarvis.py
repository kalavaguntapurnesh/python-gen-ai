import speech_recognition as sr
from openai import OpenAI
from dotenv import load_dotenv
import asyncio
from openai import AsyncOpenAI

from openai.helpers import LocalAudioPlayer

load_dotenv()

client = OpenAI()

async_client = AsyncOpenAI()

async def tts(speech: str):
    async with async_client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        instructions="Always speak in cheerful manner with full of delight and happy",
        input=speech,
        response_format="pcm",
    ) as response:
        await LocalAudioPlayer().play(response)
    

def main():
    r = sr.Recognizer() # it converts speech to text
    
    # access the user microphone
    
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        r.pause_threshold = 2
        
        print("User Speak something \n")
        audio = r.listen(source)
        
        print("Processing Audio... STT")
        
        stt = r.recognize_google(audio)
        
        print(f"User spoke this : {stt}")
        
        SYSTEM_PROMPT = f"""
        
        You're an expert voice agent. You are given the 
        transcript of what user has said using voice.
        
        You need to output as if you are an voice agent
        and whatever you speak will be converted back to 
        audio using AI and played back to user
        """
        
        
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role" : "system", "content" : SYSTEM_PROMPT},
                {"role" : "user", "content": stt}
            ]
        )
        
        
        print("AI Response is : ", response.choices[0].message.content)
        
        asyncio.run(tts(speech=response.choices[0].message.content))

main()
        
        
        