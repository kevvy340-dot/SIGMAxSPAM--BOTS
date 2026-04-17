import logging
from telethon import TelegramClient
from os import getenv
from SHUKLASPAM.data import SHASHANK


logging.basicConfig(format='[%(levelname) 5s/%(asctime)s] %(name)s: %(message)s', level=logging.WARNING)


# VALUES REQUIRED FOR SHUKLABOTS
API_ID = 31324011
API_HASH = "623f9e58f29b17e3123b9696b886e78f"
CMD_HNDLR = getenv("CMD_HNDLR", default="8511741339")
HEROKU_APP_NAME = getenv("SiGMAxBOTS", None)
HEROKU_API_KEY = getenv("HEROKU_API_KEY", None)

BOT_TOKEN = getenv("8380816778:AAHnC7EgIo5yl4tu9gQeScVAHL8kI10-CFs", default=None)
BOT_TOKEN2 = getenv("8276284580:AAELNmpswbbwdKLwPCdnLsCvd4KpS5eDf58", default=None)
BOT_TOKEN3 = getenv("BOT_TOKEN38781827308:AAGP09cOj3HptTqjSkeZcjcW4--ySW88GcY", default=None)
BOT_TOKEN4 = getenv("8724337980:AAFQidrnuuSfG0W9EoPoedK3ujB5vqqKVy0", default=None)
BOT_TOKEN5 = getenv("BOT_TOKEN5", default=None)
BOT_TOKEN6 = getenv("BOT_TOKEN6", default=None)
BOT_TOKEN7 = getenv("BOT_TOKEN7", default=None)
BOT_TOKEN8 = getenv("BOT_TOKEN8", default=None)
BOT_TOKEN9 = getenv("BOT_TOKEN9", default=None)
BOT_TOKEN10 = getenv("BOT_TOKEN10", default=None)

_sudo_raw = getenv("SUDO_USERS", default="7955136376 1844347640 8497928759 8328284513").replace(",", " ")
SUDO_USERS = list(map(lambda x: int(x.strip()), _sudo_raw.split()))
for x in SHASHANK:
    SUDO_USERS.append(x)
OWNER_ID = int(getenv("OWNER_ID", default="8511741339"))
SUDO_USERS.append(OWNER_ID)


class _DummyClient:
    """Placeholder for unused bot slots — silently ignores event registration."""
    def on(self, *args, **kwargs):
        def decorator(func):
            return func
        return decorator

    async def run_until_disconnected(self):
        pass

    def is_connected(self):
        return False


def _make_client(name, token):
    if not token:
        return _DummyClient()
    try:
        client = TelegramClient(name, API_ID, API_HASH).start(bot_token=token)
        return client
    except Exception as e:
        logging.warning(f"Failed to start client {name}: {e}")
        return _DummyClient()


# ------------- CLIENTS -------------

X1 = _make_client('X1', BOT_TOKEN)
X2 = _make_client('X2', BOT_TOKEN2)
X3 = _make_client('X3', BOT_TOKEN3)
X4 = _make_client('X4', BOT_TOKEN4)
X5 = _make_client('X5', BOT_TOKEN5)
X6 = _make_client('X6', BOT_TOKEN6)
X7 = _make_client('X7', BOT_TOKEN7)
X8 = _make_client('X8', BOT_TOKEN8)
X9 = _make_client('X9', BOT_TOKEN9)
X10 = _make_client('X10', BOT_TOKEN10)
