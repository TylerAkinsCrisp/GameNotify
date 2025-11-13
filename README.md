# GameNotify Discord Bot

GameNotify is a Discord bot that notifies a designated channel when users in the server start playing games. The bot includes features like setting a featured game of the month and enabling notifications for specific users. Free bot hosting at https://bot-hosting.net

## Features
- Send notifications when a user starts playing a game.
- Set a "Featured Game of the Month" for special notifications.
- Enable or disable notifications for specific users.
- Customizable notification channel.

## Prerequisites

1. Python 3.8+
2. `discord.py` library (version 2.0.0 or higher)
3. A Discord bot token

## Installation

1. Clone the repository or copy the bot script to your local machine:
    ```bash
    git clone https://github.com/your-repo/game-notify.git
    cd game-notify
    ```

2. Install the required Python packages:
    ```bash
    pip install discord.py
    ```

3. Create a bot in the [Discord Developer Portal](https://discord.com/developers/applications) and copy your bot token.

4. Replace the bot token in the `bot.run('YOUR_TOKEN')` section of the script with your actual token.

5. Run the bot:
    ```bash
    python bot.py
    ```

## Commands

### `!setchannel`
Set the current channel as the notification channel.
- **Usage**: `!setchannel`
- **Description**: This command will set the channel where the bot will send game notifications.

### `!setfotmgame <game_name>`
Set the featured game of the month.
- **Usage**: `!setfotmgame <game_name>`
- **Description**: This command sets the featured game for the server. If someone starts playing the featured game, the bot will send a special notification.

### `!togglespecificusers <true|false>`
Enable or disable the specific users feature.
- **Usage**: `!togglespecificusers <true|false>`
- **Description**: This command enables or disables tracking for a specific list of users for game notifications.

### `!addspecificuser <@user>`
Add a specific user to be tracked for game notifications.
- **Usage**: `!addspecificuser @username`
- **Description**: This command adds a user to the list of users that will trigger notifications when they start playing a game (if specific user tracking is enabled).

## File Structure

- `active_channels.json`: Stores the active notification channels for each server.
- `featured_game.json`: Stores the featured game of the month for each server.
- `specific_users.json`: Stores the list of specific users and their settings for each server.

## Running the Bot

To run the bot, use:
```bash
python bot.py
