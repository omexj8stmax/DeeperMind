# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

DeeperMind Pokerbot is an automated poker playing bot that works with Pokerstars, Partypoker, and GGPoker. It uses image recognition (OCR with Tesseract), Monte Carlo simulation for equity calculation, and decision-making algorithms to play poker automatically. The bot can be run either with direct mouse control or via VirtualBox for isolation.

## Development Commands

### Running the Application
```bash
# From poker directory
python main.py
```

### Testing
```bash
# Run all tests with pytest
pytest

# Run specific test file
pytest poker/tests/test_montecarlo.py

# Run with verbose logging (configured in pytest.ini)
pytest -v
```

### Linting
```bash
# Run pylint on a file
pylint poker/main.py

# Configuration is in .pylintrc with Python 3.11 target
```

### Dependencies
```bash
# Install dependencies (Mac)
pip install -r requirements_mac.txt

# Install dependencies (Windows)
pip install -r requirements_win.txt

# Note: tesserocr requires separate installation from .whl file
```

## Architecture

### Entry Point
- `poker/main.py` - Main entry point containing `run_poker()` function
  - Initializes logging via `init_logger()`
  - Launches PyQt6 GUI (`UiPokerbot`)
  - Spawns main game thread (`ThreadManager`)
  - Spawns REST API thread (`local_restapi`)

### Core Game Loop (ThreadManager in main.py)
The main game logic runs in a continuous loop:
1. **Screenshot & Table Recognition** - Captures poker table state
2. **Monte Carlo Simulation** - Calculates equity via `run_montecarlo_wrapper()`
3. **Decision Making** - `Decision.make_decision()` determines action
4. **Mouse Action** - Executes decision via `MouseMoverTableBased`
5. **Logging** - Records game data for strategy analysis

### Key Modules

**poker/scraper/**
- `table_screen_based.py` - Screen capture and table state extraction (inherits from Table)
- `table.py` - Base table class with general operations
- `table_scraper.py` - OCR and image recognition using Tesseract and OpenCV
- `table_scraper_nn.py` - Neural network-based table recognition (optional)

**poker/decisionmaker/**
- `decisionmaker.py` - Core decision logic using equity curves and strategy parameters
- `montecarlo_python.py` - Python-based Monte Carlo simulation for equity calculation
- `montecarlo_numpy.py` - Faster numpy-based implementation (some tests failing)
- `current_hand_memory.py` - Tracks state across betting rounds (History, CurrentHandPreflopState)
- `outs_calculator.py` - Calculates poker outs for drawing hands
- `genetic_algorithm.py` - Strategy optimization
- Preflop equity data stored in `preflop_equity.json` and `preflop_equity-50.json`

**poker/tools/**
- `strategy_handler.py` - Loads/saves strategies from remote DB
- `mongo_manager.py` - Database operations for table mappings and game logs
- `game_logger.py` - Records hand history and strategy performance
- `mouse_mover.py` - Controls mouse movements and clicks
- `screen_operations.py` - Screenshot utilities
- `vbox_manager.py` - VirtualBox integration for isolated execution

**poker/gui/**
- `gui_launcher.py` - PyQt6 main window (UiPokerbot)
- `action_and_signals.py` - Qt signals for thread-safe GUI updates (UIActionAndSignals)
- `plots/` - Matplotlib-based visualizations for equity, funds, strategy analysis

**poker/pymouse/**
- Cross-platform mouse control (unix.py, windows.py, mac.py, wayland.py, x11.py)

### Data Flow
1. **Table → Decision**: `TableScreenBased` scrapes table state, passes to `Decision`
2. **Decision → Monte Carlo**: Equity calculated by `run_montecarlo_wrapper()`
3. **Strategy + Equity → Action**: `Decision.make_decision()` uses strategy parameters and equity curves
4. **Action → Mouse**: Decision passed to `MouseMoverTableBased.mouse_action()`
5. **Results → Logger**: `GameLogger.write_log_file()` records outcome

### Threading Model
- Main thread: PyQt6 event loop
- ThreadManager: Game loop (screenshot → decision → action)
- REST API thread: Local API server (daemon)
- Logging thread: Async database writes (daemon, spawned per hand)

### Configuration
- `poker/config_default.ini` - Default settings template
- `poker/config.ini` - User settings (table scraper, login, control mode, strategy)
- Strategy parameters loaded from remote database via StrategyHandler
- Table mappings (OCR templates) stored in MongoDB

### Important Constants
- `poker/tools/constants.py` - Screen crop dimensions, OCR thresholds
- Version number in `main.py` (currently 6.76)
- Pylint configured for Python 3.11, max line length 100

### Testing
- Tests in `poker/tests/`
- Test screenshots in `poker/tests/screenshots/`
- Test cards in `poker/tests/test_cards/`
- pytest.ini configures INFO level logging with timestamps

### Neural Network Support
- Optional TensorFlow/Keras models for table recognition
- Models stored in MongoDB, loaded as JSON + weights (.h5)
- Flag: `table_dict['use_neural_network']`
- Training data augmentation based on templates

### OCR (Tesseract)
- `tessdata/` contains Tesseract trained data files
- `tesserocr` Python wrapper (requires manual .whl installation)
- Used for reading cards, pot values, player names, bet amounts

### External Dependencies
- Database: Remote MongoDB for strategies and table mappings
- Preflop sheets: Excel files loaded from URLs (openpyxl)
- Update checker: Queries remote server for version updates
