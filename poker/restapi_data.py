"""Data accessor for REST API - wraps GameLogger and bot state"""
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

log = logging.getLogger(__name__)


class RESTAPIDataAccessor:
    """Provides data from GameLogger and bot state for REST API endpoints"""

    def __init__(self, game_logger=None, thread_manager=None):
        """
        Initialize data accessor

        Args:
            game_logger: GameLogger instance for querying game data
            thread_manager: ThreadManager instance for current game state
        """
        self.game_logger = game_logger
        self.thread_manager = thread_manager
        self._strategy_cache = {}
        self._cache_time = None

    def get_current_game(self) -> Dict[str, Any]:
        """
        Get current hand data from thread manager

        Returns dict with:
        - equity: Hand equity (0-1)
        - decision: Current decision (FOLD, CALL, BET, etc)
        - strategy: Current strategy name
        - call_limit: Max willing to call
        - bet_limit: Max willing to bet
        - outs: Drawing outs available
        - monte_carlo_progress: MC simulation count
        - your_cards: List of card strings
        - community_cards: List of card strings
        - pot: Total pot value
        - stage: Game stage (PreFlop/Flop/Turn/River)
        - timestamp: Current timestamp
        """
        if not self.thread_manager:
            return {
                "error": "Bot not running or data unavailable",
                "equity": 0,
                "decision": "UNKNOWN",
            }

        try:
            # Extract current game state from thread manager
            state = {
                "equity": getattr(self.thread_manager, "equity", 0),
                "decision": getattr(self.thread_manager, "decision", "UNKNOWN"),
                "strategy": getattr(self.thread_manager, "current_strategy", "Unknown"),
                "call_limit": getattr(self.thread_manager, "call_limit", 0),
                "bet_limit": getattr(self.thread_manager, "bet_limit", 0),
                "outs": getattr(self.thread_manager, "outs", 0),
                "monte_carlo_progress": getattr(
                    self.thread_manager, "mc_runs", 0
                ),  # Number of MC simulations
                "your_cards": getattr(self.thread_manager, "my_cards", []),
                "community_cards": getattr(self.thread_manager, "cards_on_table", []),
                "pot": getattr(self.thread_manager, "total_pot", 0),
                "stage": getattr(self.thread_manager, "game_stage", "Unknown"),
                "timestamp": datetime.now().isoformat(),
            }
            return state
        except Exception as e:
            log.error(f"Error getting current game state: {e}")
            return {"error": str(e), "timestamp": datetime.now().isoformat()}

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get current session statistics

        Returns dict with:
        - games_played: Total games played
        - wins: Number of wins
        - losses: Number of losses
        - win_rate: Win percentage (0-1)
        - total_profit: Total profit/loss in currency
        - roi: Return on investment (0-1)
        - actions: Dict with fold%, call%, bet% distribution
        - current_strategy: Currently active strategy
        """
        if not self.game_logger:
            return {
                "error": "Game logger not available",
                "games_played": 0,
                "win_rate": 0,
            }

        try:
            # Get game count and performance
            game_count = self.game_logger.get_game_count("", my_computer_only=True)
            win_count = 0  # TODO: Query actual wins from logger

            stats = {
                "games_played": game_count or 0,
                "wins": win_count,
                "losses": max(0, (game_count or 0) - win_count),
                "win_rate": (
                    win_count / (game_count or 1) if game_count else 0
                ),  # Avoid division by zero
                "total_profit": 0,  # TODO: Get from game logger return data
                "roi": 0,  # TODO: Calculate ROI
                "actions": {
                    "fold": 0.35,  # TODO: Get from action distribution
                    "call": 0.42,
                    "bet": 0.23,
                },
                "current_strategy": getattr(
                    self.thread_manager, "current_strategy", "Unknown"
                ),
            }
            return stats
        except Exception as e:
            log.error(f"Error getting statistics: {e}")
            return {
                "error": str(e),
                "games_played": 0,
                "win_rate": 0,
            }

    def get_strategies(self) -> Dict[str, List[Dict[str, Any]]]:
        """
        Get all strategies with performance metrics

        Returns dict with 'strategies' list containing:
        - name: Strategy name
        - games: Total games played with strategy
        - win_rate: Win percentage
        - profit: Total profit/loss
        - roi: Return on investment
        - win_per_100: Wins per 100 hands
        """
        if not self.game_logger:
            return {"strategies": [], "error": "Game logger not available"}

        try:
            # Get list of strategies
            strategy_list = self.game_logger.get_played_strategy_list()

            strategies = []
            for strategy_name in strategy_list or []:
                try:
                    game_count = self.game_logger.get_game_count(
                        strategy_name, my_computer_only=True
                    )
                    profit = 0  # TODO: Get from get_strategy_return

                    strategies.append(
                        {
                            "name": strategy_name,
                            "games": game_count or 0,
                            "win_rate": 0.50,  # TODO: Calculate from real data
                            "profit": profit,
                            "roi": 0,  # TODO: Calculate ROI
                            "win_per_100": 50 if game_count else 0,  # TODO: Calculate
                        }
                    )
                except Exception as e:
                    log.warning(f"Error getting stats for strategy {strategy_name}: {e}")
                    continue

            return {"strategies": strategies}
        except Exception as e:
            log.error(f"Error getting strategies: {e}")
            return {"strategies": [], "error": str(e)}

    def get_hands(self, page: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        Get paginated hand history

        Args:
            page: Page number (1-indexed)
            page_size: Number of hands per page

        Returns dict with:
        - hands: List of hands with id, equity, decision, outcome, profit
        - total: Total number of hands available
        - page: Current page
        - page_size: Hands per page
        """
        if not self.game_logger:
            return {
                "hands": [],
                "total": 0,
                "error": "Game logger not available",
            }

        try:
            # TODO: Implement hand history pagination
            # For now, return empty list
            return {
                "hands": [],
                "total": 0,
                "page": page,
                "page_size": page_size,
            }
        except Exception as e:
            log.error(f"Error getting hands: {e}")
            return {
                "hands": [],
                "total": 0,
                "error": str(e),
            }

    def get_hand_detail(self, hand_id: str) -> Dict[str, Any]:
        """
        Get detailed information for a specific hand

        Args:
            hand_id: ID of the hand to retrieve

        Returns dict with complete hand history including all streets and decisions
        """
        if not self.game_logger:
            return {"error": "Game logger not available"}

        try:
            # TODO: Implement hand detail retrieval
            # Query MongoDB for full hand history
            return {
                "hand_id": hand_id,
                "streets": [],
                "error": "Not yet implemented",
            }
        except Exception as e:
            log.error(f"Error getting hand detail: {e}")
            return {"error": str(e)}

    def get_strategy_detail(self, strategy_name: str) -> Dict[str, Any]:
        """
        Get detailed performance breakdown for a specific strategy

        Args:
            strategy_name: Name of the strategy

        Returns dict with:
        - strategy_name: Strategy name
        - total_games: Total games played
        - performance_over_time: List of daily/weekly performance data
        - position_breakdown: Performance by table position
        """
        if not self.game_logger:
            return {"error": "Game logger not available"}

        try:
            game_count = self.game_logger.get_game_count(
                strategy_name, my_computer_only=True
            )

            return {
                "strategy_name": strategy_name,
                "total_games": game_count or 0,
                "performance_over_time": [],  # TODO: Get daily performance
                "position_breakdown": {},  # TODO: Get position stats
            }
        except Exception as e:
            log.error(f"Error getting strategy detail: {e}")
            return {"error": str(e)}
