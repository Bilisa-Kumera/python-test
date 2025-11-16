import asyncio
import websockets

async def test_ws():
    uri = "ws://165.22.66.188:4024"
    try:
        async with websockets.connect(uri) as websocket:
            await websocket.send("Hello")
            response = await websocket.recv()
            print(f"Response: {response}")
    except Exception as e:
        print(f"Connection failed: {e}")

asyncio.run(test_ws())
