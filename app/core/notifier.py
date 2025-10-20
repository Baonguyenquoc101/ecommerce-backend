import asyncio
from fastapi import WebSocket

admin_connections = []

async def register_admin(ws: WebSocket):
    await ws.accept()
    admin_connections.append(ws)

async def unregister_admin(ws: WebSocket):
    if ws in admin_connections:
        admin_connections.remove(ws)

async def notify_admins(message: str):
    # Gửi song song đến tất cả admin đang kết nối
    tasks = []
    for ws in admin_connections:
        tasks.append(ws.send_text(message))
    if tasks:
        await asyncio.gather(*tasks)
