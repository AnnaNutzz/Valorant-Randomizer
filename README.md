# Valorant Agent Picker Bot

A Discord bot that allows users to pick a random Valorant agent using interactive buttons.

## Features

- Interactive buttons for specific users (Anna, Shades, etc.) and extra slots.
- Randomly selects a Valorant agent.
- Displays the agent's name, custom emoji, and an image.

## Prerequisites

- Python 3.8 or higher (did in 3.14.0)
- A Discord Bot Token (with Message Content Intent enabled)

## Setup

1. **Clone or Download** the repository.

2. **Install Dependencies**:
   Open a terminal in the project folder and run:

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:

   - Ensure you have a `.env` file in the project root.
   - Add your bot token:
     ```env
     TOKEN=your_discord_bot_token_here
     ```

4. **Assets**:
   - Ensure the `assets` folder contains the PNG images for all agents (e.g., `astra.png`, `jett.png`, etc.).

## Running the Bot

Run the following command in your terminal:

```bash
python main.py
```

## Usage

1. Invite the bot to your server.
2. In a text channel, type:
   ```
   ?picker
   ```
3. Click the button with your name (or an Extra slot) to get a random agent!

## Troubleshooting

### Privileged Intents Error

If you see an error about "Privileged Intents", you must enable **Message Content Intent** in the Discord Developer Portal:

1. Go to [Discord Developer Portal](https://discord.com/developers/applications).
2. Select your App -> **Bot**.
3. Scroll to **Privileged Gateway Intents**.
4. Enable **Message Content Intent**.
5. Click **Save Changes**.
