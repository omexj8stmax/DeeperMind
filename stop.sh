#!/bin/bash

# Poker Bot + Dashboard Stop Script
# Cleanly stops both the bot API and web dashboard

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🛑 Stopping Poker Bot Dashboard...${NC}\n"

# Stop dashboard
echo -e "${YELLOW}✓ Stopping Dashboard...${NC}"
if pgrep -f "npm run dev" > /dev/null; then
    pkill -f "npm run dev"
    echo -e "${GREEN}  Dashboard stopped${NC}"
else
    echo -e "${YELLOW}  Dashboard not running${NC}"
fi

# Stop bot
echo -e "${YELLOW}✓ Stopping Poker Bot API...${NC}"
if pgrep -f "python3.11 poker/main.py" > /dev/null; then
    pkill -f "python3.11 poker/main.py"
    echo -e "${GREEN}  Bot API stopped${NC}"
else
    echo -e "${YELLOW}  Bot API not running${NC}"
fi

sleep 1

echo -e "\n${GREEN}✓ All services stopped${NC}\n"

# Show any remaining processes
REMAINING=$(pgrep -f "poker" 2>/dev/null || true)
if [ -z "$REMAINING" ]; then
    echo -e "${GREEN}No poker processes running${NC}\n"
else
    echo -e "${YELLOW}Warning: Found remaining processes:${NC}"
    echo "$REMAINING"
    echo -e "${YELLOW}Run: pkill -9 -f poker${NC}\n"
fi
