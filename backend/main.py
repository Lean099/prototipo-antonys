from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from config.database import Base, engine
from routes import (
    user_routes,
    auth_routes,
    test_routes,
    address_routes,
    products_routes,
    categories_routes,
    product_size_routes,
    order_routes,
    dashboard_routes,
    business_settings_routes,
)
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from config.rate_limiter import limiter

app = FastAPI()

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Crear tablas
Base.metadata.create_all(bind=engine)

# Middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(user_routes.router)
app.include_router(auth_routes.router)
app.include_router(address_routes.router)
app.include_router(products_routes.router)
app.include_router(categories_routes.router)
app.include_router(product_size_routes.router)
app.include_router(order_routes.router)
app.include_router(dashboard_routes.router)
app.include_router(business_settings_routes.router)
app.include_router(test_routes.router)


@app.get("/")
def root():
    return {"message": "API Running"}
