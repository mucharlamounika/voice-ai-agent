import time
from fastapi import FastAPI, WebSocket
from backend.routes.appointment_routes import router as appointment_router
from services.speech_to_text import transcribe_audio
from services.text_to_speech import synthesize_speech
from agent.reasoning.agent import VoiceAgent

app = FastAPI()
app.include_router(appointment_router)

agent = VoiceAgent()

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    while True:
        data = await ws.receive_bytes()

        start = time.time()

        # Speech-to-text
        text = transcribe_audio(data)
        stt_time = time.time()

        # Agent reasoning
        response = agent.process(text)
        reasoning_time = time.time()

        # Text-to-speech
        audio = synthesize_speech(response)
        tts_time = time.time()

        end = time.time()

        print("STT latency:", stt_time - start, "seconds")
        print("Reasoning latency:", reasoning_time - stt_time, "seconds")
        print("TTS latency:", tts_time - reasoning_time, "seconds")
        print("Total latency:", end - start, "seconds")

        await ws.send_bytes(audio)
