import discord
from discord.ext import commands
import json
import os

intents = discord.Intents.default()
intents.presences = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Files to store data
CHANNEL_FILE = "active_channels.json"
FOTM_FILE = "featured_game.json"
USERS_FILE = "specific_users.json"

# Load the channel IDs from the file if it exists
def load_channels():
    if os.path.exists(CHANNEL_FILE):
        with open(CHANNEL_FILE, 'r') as f:
            return json.load(f)
    return {}

# Save the channel IDs to the file
def save_channels(channels):
    with open(CHANNEL_FILE, 'w') as f:
        json.dump(channels, f)

# Load the featured game from the file if it exists
def load_featured_game():
    if os.path.exists(FOTM_FILE):
        with open(FOTM_FILE, 'r') as f:
            return json.load(f)
    return {}

# Save the featured game to the file
def save_featured_game(featured_game):
    with open(FOTM_FILE, 'w') as f:
        json.dump(featured_game, f)

# Load the specific users and settings from the file if it exists
def load_specific_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

# Save the specific users and settings to the file
def save_specific_users(specific_users):
    with open(USERS_FILE, 'w') as f:
        json.dump(specific_users, f)

# Store the channel IDs for each server
active_channels = load_channels()
# Store the featured game for each server
featured_game = load_featured_game()
# Store specific users for each server
specific_users = load_specific_users()

@bot.event
async def on_ready():
    print(f'[DEBUG] Logged in as {bot.user.name}')
    for guild_id, channel_id in active_channels.items():
        channel = bot.get_channel(channel_id)
        if channel:
            print(f'[DEBUG] Loaded active channel: #{channel.name} in guild {channel.guild.name}')
        else:
            print(f'[DEBUG] Failed to load the active channel for guild ID {guild_id}.')

@bot.command(name='setchannel')
async def set_channel(ctx):
    global active_channels
    active_channels[str(ctx.guild.id)] = ctx.channel.id
    save_channels(active_channels)
    await ctx.send(f'Notifications will now be sent in this channel: #{ctx.channel.name}')

@bot.command(name='setfotmgame')
async def set_fotm_game(ctx, *, game_name: str):
    global featured_game
    guild_id = str(ctx.guild.id)
    featured_game[guild_id] = game_name
    save_featured_game(featured_game)
    await ctx.send(f'The featured game of the month is now set to: **{game_name}**!')

# Command to enable/disable the specific users feature
@bot.command(name='togglespecificusers')
async def toggle_specific_users(ctx, enabled: bool):
    guild_id = str(ctx.guild.id)
    if guild_id not in specific_users:
        specific_users[guild_id] = {'enabled': False, 'users': []}
    specific_users[guild_id]['enabled'] = enabled
    save_specific_users(specific_users)
    status = "enabled" if enabled else "disabled"
    await ctx.send(f'Specific users feature has been {status}.')

# Command to add a user to the specific users list
@bot.command(name='addspecificuser')
async def add_specific_user(ctx, member: discord.Member):
    guild_id = str(ctx.guild.id)
    if guild_id not in specific_users:
        specific_users[guild_id] = {'enabled': False, 'users': []}

    specific_users[guild_id]['users'].append(member.id)
    save_specific_users(specific_users)
    await ctx.send(f'User {member.name} has been added to the specific users list.')

# Track the last known activity for each user in each server
last_activity = {}

@bot.event
async def on_presence_update(before, after):
    guild_id = str(after.guild.id)
    active_channel_id = active_channels.get(guild_id)

    if active_channel_id:
        active_channel = bot.get_channel(active_channel_id)
        current_fotm_game = featured_game.get(guild_id, "")

        # Check if specific users feature is enabled
        specific_users_enabled = specific_users.get(guild_id, {}).get('enabled', False)
        specific_user_list = specific_users.get(guild_id, {}).get('users', [])

        # If specific users feature is enabled, skip if the user is not in the list
        if specific_users_enabled and after.id not in specific_user_list:
            return

        user_last_activity_key = f'{guild_id}-{after.id}'

        # Check if the user has stopped playing any game
        if not any(activity.type == discord.ActivityType.playing for activity in after.activities):
            if user_last_activity_key in last_activity:
                del last_activity[user_last_activity_key]

        for activity in after.activities:
            if activity.type == discord.ActivityType.playing:
                if last_activity.get(user_last_activity_key) != activity.name:
                    if activity.name == current_fotm_game:
                        await active_channel.send(f'@here 🎮 **{after.name}** has just started playing **{activity.name}**! 🎉')
                    else:
                        await active_channel.send(f'🎮 **{after.name}** has just started playing **{activity.name}**! 🎉')

                    last_activity[user_last_activity_key] = activity.name
                    break
bot.run('')
