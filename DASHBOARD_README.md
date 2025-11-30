# Poker Bot Web Dashboard

A modern React + Vite dashboard for monitoring your poker bot in real-time.

## Features

✅ **Real-Time Statistics**
- Live game count, win rate, profit/loss, and ROI
- Action distribution breakdown (fold%, call%, bet%)
- Current strategy tracking

✅ **Strategy Comparison**
- Sortable table comparing all strategies
- Performance metrics: games played, win rate, profit, ROI
- Win rate per 100 hands (standardized metric)

✅ **Live Polling**
- Real-time data updates every 1-2 seconds
- Automatic refresh while bot is running
- Responsive error handling

## Installation

### Backend (Poker Bot)
The REST API is already integrated. Make sure the bot is running:

```bash
cd /Users/j8stmax/Poker-master
PYTHONPATH=/Users/j8stmax/Poker-master:$PYTHONPATH python3.11 poker/main.py
```

The API server listens on `http://localhost:8005`

### Frontend (Dashboard)

```bash
cd /Users/j8stmax/Poker-master/dashboard
npm install
npm run dev
```

The dashboard will start on `http://localhost:5173`

## Usage

1. **Start the Poker Bot**
   ```bash
   PYTHONPATH=/Users/j8stmax/Poker-master:$PYTHONPATH python3.11 poker/main.py
   ```

2. **Start the Dashboard**
   ```bash
   cd dashboard
   npm run dev
   ```

3. **Open in Browser**
   - Navigate to `http://localhost:5173`
   - View live stats, strategy performance, and game metrics

## Project Structure

```
dashboard/
├── src/
│   ├── api/
│   │   └── client.js              # Axios API wrapper
│   ├── components/
│   │   ├── RealTimeStats.jsx      # Live statistics display
│   │   ├── RealTimeStats.module.css
│   │   ├── StrategyComparison.jsx # Strategy comparison table
│   │   └── StrategyComparison.module.css
│   ├── hooks/
│   │   ├── useCurrentGame.js      # Poll current game data (1s interval)
│   │   ├── useGameStats.js        # Fetch statistics (2s interval)
│   │   └── useStrategies.js       # Fetch strategy list
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
├── package.json
└── vite.config.js
```

## Backend API Endpoints

### Live Game Data
```
GET /api/current-game
```
Returns current hand equity, decision, strategy, and game state.

### Session Statistics
```
GET /api/statistics
```
Returns games played, win rate, profit, ROI, and action distribution.

### Strategy List
```
GET /api/strategies
```
Returns all strategies with performance metrics.

### Strategy Details
```
GET /api/strategy/{strategy_name}
```
Returns detailed stats for a specific strategy.

### Hand History
```
GET /api/hands?page=1&page_size=20
```
Returns paginated hand history.

### Hand Details
```
GET /api/hands/{hand_id}
```
Returns detailed information for a specific hand.

## Backend Implementation

### Files Modified/Created

1. **poker/restapi_data.py** (NEW)
   - RESTAPIDataAccessor class
   - Wraps GameLogger for REST endpoints
   - Provides data formatting and caching

2. **poker/restapi_local.py** (MODIFIED)
   - Extended with 6 new API endpoints
   - Integrated RESTAPIDataAccessor
   - CORS support for localhost:5173 and 3000

3. **poker/main.py** (MODIFIED)
   - Passes GameLogger and ThreadManager to REST API
   - Enables real-time game state access

## Development

### Build Dashboard
```bash
npm run build
```

### Preview Production Build
```bash
npm run preview
```

### Dev Tools
- **Hot Module Replacement (HMR)**: Code changes auto-reload in browser
- **CSS Modules**: Scoped styles for components
- **Recharts**: For data visualization (pie charts, line charts)
- **Axios**: For HTTP requests

## Future Enhancements

- [ ] Hand replay with step-by-step visualization
- [ ] Position-based statistics breakdown
- [ ] Equity range heatmaps
- [ ] Opponent profiling and tendencies
- [ ] WebSocket integration for real-time updates (vs polling)
- [ ] Historical charts (funds progression, equity distribution)
- [ ] Performance metrics by hand type
- [ ] Export session data to CSV

## Troubleshooting

### Dashboard won't connect to bot API
- Ensure bot is running: `PYTHONPATH=/Users/j8stmax/Poker-master:$PYTHONPATH python3.11 poker/main.py`
- Check bot is listening on port 8005: `lsof -i :8005`
- Verify no firewall blocking localhost:8005

### No data displaying
- Wait 2-3 seconds for initial data fetch
- Check browser console for errors (F12 → Console)
- Ensure bot has played at least one hand

### "Cannot GET /api/statistics"
- REST API endpoints not initialized
- Verify bot is running with GameLogger passed to API
- Check poker/main.py line 315 has correct arguments

## License

Part of the Poker Bot project. See main LICENSE file.
