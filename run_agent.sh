#!/bin/bash
# Cross-Platform UI Agent - Unix/Linux/macOS Launcher

echo
echo "========================================"
echo "  Cross-Platform UI Agent"
echo "========================================"
echo

# Check if virtual environment exists
if [ ! -f "venv/bin/activate" ]; then
    echo "Virtual environment not found!"
    echo "Please run: python3 install.py"
    echo
    exit 1
fi

# Check if config file exists
if [ ! -f "config.json" ]; then
    echo "Configuration file not found!"
    echo "Please run: python3 install.py"
    echo
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Run the agent in interactive mode
echo "Starting Cross-Platform UI Agent..."
echo
python scripts/run_agent.py --interactive

# Check exit status
if [ $? -ne 0 ]; then
    echo
    echo "Agent exited with an error."
    read -p "Press Enter to continue..."
fi

