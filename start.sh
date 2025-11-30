#!/bin/bash

# Poker Bot + Dashboard Startup Script
# Starts both the bot API and web dashboard

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo -e "${BLUE}🎰 Poker Bot Dashboard Startup${NC}\n"

# Check if Python 3.11 is available
echo -e "${YELLOW}✓ Checking Python installation...${NC}"
if ! command -v python3.11 &> /dev/null; then
    echo -e "${RED}✗ Python 3.11 not found. Please install it first.${NC}"
    exit 1
fi
PYTHON_VERSION=$(python3.11 --version)
echo -e "${GREEN}  Found: $PYTHON_VERSION${NC}\n"

# Check if Node.js is available
echo -e "${YELLOW}✓ Checking Node.js installation...${NC}"
if ! command -v npm &> /dev/null; then
    echo -e "${RED}✗ npm not found. Please install Node.js first.${NC}"
    exit 1
fi
NODE_VERSION=$(node --version)
NPM_VERSION=$(npm --version)
echo -e "${GREEN}  Node: $NODE_VERSION, npm: $NPM_VERSION${NC}\n"

# Kill any previous instances
echo -e "${YELLOW}✓ Cleaning up old processes...${NC}"
pkill -f "python3.11 poker/main.py" 2>/dev/null || true
pkill -f "npm run dev" 2>/dev/null || true
sleep 1
echo -e "${GREEN}  Done${NC}\n"

# Start Poker Bot API
echo -e "${YELLOW}▶ Starting Poker Bot API (http://localhost:8005)...${NC}"
cd "$SCRIPT_DIR/poker"
export PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH"
nohup python3.11 main.py > "$SCRIPT_DIR/.bot.log" 2>&1 &
BOT_PID=$!
echo -e "${GREEN}  PID: $BOT_PID${NC}"
echo -e "${GREEN}  Logs: tail -f .bot.log${NC}\n"

# Wait for bot to start
sleep 3

# Check if bot is running
if ! kill -0 $BOT_PID 2>/dev/null; then
    echo -e "${RED}✗ Bot failed to start. Check logs:${NC}"
    cat "$SCRIPT_DIR/.bot.log"
    exit 1
fi

# Check if API is responding
echo -e "${YELLOW}✓ Waiting for API to be ready...${NC}"
for i in {1..10}; do
    if curl -s http://localhost:8005/get_computer_name > /dev/null 2>&1; then
        echo -e "${GREEN}  API is ready!${NC}\n"
        break
    fi
    echo -n "."
    sleep 1
done

# Start Dashboard
echo -e "${YELLOW}▶ Starting Dashboard (http://localhost:5173)...${NC}"
cd "$SCRIPT_DIR/dashboard"

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo -e "${YELLOW}  Installing dependencies...${NC}"
    npm install
fi

echo -e "${GREEN}  Starting dev server...${NC}\n"
npm run dev &
DASHBOARD_PID=$!

# Wait a bit for dashboard to start
sleep 2

echo -e "\n${GREEN}════════════════════════════════════════════${NC}"
echo -e "${GREEN}✓ Both services started successfully!${NC}"
echo -e "${GREEN}════════════════════════════════════════════${NC}\n"

echo -e "${BLUE}📊 Access the dashboard at:${NC}"
echo -e "  ${GREEN}http://localhost:5173${NC}\n"

echo -e "${BLUE}📡 Bot API running at:${NC}"
echo -e "  ${GREEN}http://localhost:8005${NC}\n"

echo -e "${BLUE}🛑 To stop all services:${NC}"
echo -e "  ${YELLOW}pkill -f 'python3.11 poker/main.py'${NC}"
echo -e "  ${YELLOW}pkill -f 'npm run dev'${NC}\n"

echo -e "${BLUE}📝 To view bot logs:${NC}"
echo -e "  ${YELLOW}tail -f .bot.log${NC}\n"

# Keep script running
wait $BOT_PID
