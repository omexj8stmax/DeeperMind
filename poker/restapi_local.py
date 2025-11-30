"""Local Restapi used for React frontend"""
import io
import logging

import uvicorn
from fastapi import FastAPI, Response, Query
from fastapi.middleware.cors import CORSMiddleware

from poker.tools.helper import COMPUTER_NAME
from poker.tools.screen_operations import take_screenshot
from poker.restapi_data import RESTAPIDataAccessor

log = logging.getLogger(__name__)

app = FastAPI()
data_accessor = None


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "http://deepermind-pokerbot.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def set_data_accessor(game_logger, thread_manager):
    """Initialize data accessor with game logger and thread manager"""
    global data_accessor
    data_accessor = RESTAPIDataAccessor(game_logger, thread_manager)
    log.info("REST API data accessor initialized")


def local_restapi(game_logger=None, thread_manager=None):
    """Start REST API server"""
    if game_logger and thread_manager:
        set_data_accessor(game_logger, thread_manager)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/take_screenshot")
    async def get_screenshot_result():
        screenshot = take_screenshot()
        image_bytes_io = io.BytesIO()
        screenshot.save(image_bytes_io, format="PNG")
        return Response(content=image_bytes_io.getvalue(), media_type="image/png")

    @app.get("/api/current-game")
    async def get_current_game():
        """Get current hand data"""
        if data_accessor is None:
            return {"error": "Data accessor not initialized"}
        return data_accessor.get_current_game()

    @app.get("/api/statistics")
    async def get_statistics():
        """Get current session statistics"""
        if data_accessor is None:
            return {"error": "Data accessor not initialized"}
        return data_accessor.get_statistics()

    @app.get("/api/strategies")
    async def get_strategies():
        """Get all strategies with performance metrics"""
        if data_accessor is None:
            return {"error": "Data accessor not initialized"}
        return data_accessor.get_strategies()

    @app.get("/api/strategy/{strategy_name}")
    async def get_strategy_detail(strategy_name: str):
        """Get detailed stats for a specific strategy"""
        if data_accessor is None:
            return {"error": "Data accessor not initialized"}
        return data_accessor.get_strategy_detail(strategy_name)

    @app.get("/api/hands")
    async def get_hands(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100)):
        """Get paginated hand history"""
        if data_accessor is None:
            return {"error": "Data accessor not initialized"}
        return data_accessor.get_hands(page, page_size)

    @app.get("/api/hands/{hand_id}")
    async def get_hand_detail(hand_id: str):
        """Get detailed info for a specific hand"""
        if data_accessor is None:
            return {"error": "Data accessor not initialized"}
        return data_accessor.get_hand_detail(hand_id)

    @app.get("/get_computer_name")
    async def get_computer_name():
        return {"computer_name": COMPUTER_NAME}

    uvicorn.run(app, host="127.0.0.1", port=8005)
