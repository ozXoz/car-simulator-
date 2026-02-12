from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json

from car_state import CarState
from physics import update_physics

app = FastAPI()

# ✅ CORS (THIS FIXES FIREFOX WS ISSUE)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # localhost, vite, etc
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

car = CarState()



@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    print("Client connected")

    try:
        while True:
            # RECEIVE COMMANDS
            try:
                data = await asyncio.wait_for(ws.receive_text(), timeout=0.01)
                message = json.loads(data)

                if message["type"] == "ENGINE_START":
                    car.start_engine()

                elif message["type"] == "ENGINE_STOP":
                    car.stop_engine()

                elif message["type"] == "GEAR_SET":
                    car.set_gear(message["gear"])

                elif message["type"] == "THROTTLE_SET":
                    car.set_throttle(message["value"])

                elif message["type"] == "BRAKE_SET":
                    car.set_brake(message["value"])

            except asyncio.TimeoutError:
                pass

            # PHYSICS UPDATE
            update_physics(car)

            # SEND STATE
            await ws.send_json(car.to_dict())

            await asyncio.sleep(0.1)

    except Exception as e:
        print("Client disconnected:", e)


@app.get("/")
def health_check():
    return {"status": "vw-backend running"}
