from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, user, category, product, cart, order, payment
from app.core.notifier import register_admin, unregister_admin, notify_admins

# =====================================
# ⚙️ Cấu hình CORS
# =====================================
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app = FastAPI(
    title="E-commerce Backend",
    description="API backend for React e-commerce platform using FastAPI & MySQL",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================
# 🔗 Gắn các router
# =====================================
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(category.router)
app.include_router(product.router)
app.include_router(cart.router)
app.include_router(order.router)
app.include_router(payment.router)

# =====================================
# 📡 WebSocket cho admin
# =====================================
@app.websocket("/ws/admin")
async def websocket_admin(ws: WebSocket):
    await register_admin(ws)
    try:
        while True:
            await ws.receive_text()  # có thể dùng để nhận ping/pong
    except Exception:
        await unregister_admin(ws)

# =====================================
# 🚀 Root endpoint
# =====================================
@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}
