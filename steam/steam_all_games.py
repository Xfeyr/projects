import os
from steam_web_api import Steam

KEY = "68CB4A249DE03465D759301E78F782B5"
steam = Steam(KEY)

steam_id = 76561199140417257
user = steam.users.get_owned_games(steam_id)

for game in user['games']:
    print(f"Название: {game["name"]} - {round(game["playtime_forever"] / 60, 1)} ч.\n")