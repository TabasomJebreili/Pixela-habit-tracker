# Pixela Habit Tracker (Practice Project)

![demo](pixela.png)

A simple Python project that connects to the [Pixela API](https://pixe.la/) to track daily study time as a visual graph.
This project allows you to create a **daily study graph** and record, update, or delete the minutes you studied each day.


## Features
- Log daily study minutes
- Automatically create a visual graph
- Update or delete existing entries
- Secure usage with `.env` file for sensitive data

## ⚙️ Setup
1. Install dependencies:
   ```bash
   pip install requests python-dotenv
2. Create a .env file: 
PIXELA_TOKEN=your_token
PIXELA_USERNAME=your_username
PIXELA_GRAPH_ID=mygraphid
3. Run the script: python main.py

### Commented-out Operations

Some operations in the code (creating/updating/deleting data) are **commented out by default** to prevent accidental changes to your Pixela account.

**How to use them safely:**
1. Uncomment the line you want to run.
2. Execute the program.
3. Once the action is complete, **comment the line again** to avoid repeating it unintentionally.

> This ensures your real data is safe while allowing you to test or update it when needed.

MIT License
