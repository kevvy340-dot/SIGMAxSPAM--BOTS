from keep_alive import keep_alive
keep_alive()

import sys
import glob
import asyncio
import logging
import importlib
import urllib3
from pathlib import Path
from config import X1, X2, X3, X4, X5, X6, X7, X8, X9, X10
from config import _DummyClient


logging.basicConfig(format='[%(levelname) 5s/%(asctime)s] %(name)s: %(message)s', level=logging.WARNING)

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def load_plugins(plugin_name):
    path = Path(f"SIGMASPAM/modules/{plugin_name}.py")
    spec = importlib.util.spec_from_file_location(f"SIGMASPAM.modules.{plugin_name}", path)
    load = importlib.util.module_from_spec(spec)
    load.logger = logging.getLogger(plugin_name)
    spec.loader.exec_module(load)
    sys.modules["SIGMASPAM.modules." + plugin_name] = load
    print("𝗦𝗜𝗚𝗠𝗔 𝗛𝗔𝗦 𝗜𝗠𝗣𝗢𝗥𝗧𝗘𝗗 " + plugin_name)


files = glob.glob("SIGMASPAM/modules/*.py")
for name in files:
    with open(name) as a:
        patt = Path(a.name)
        plugin_name = patt.stem
        load_plugins(plugin_name.replace(".py", ""))

print("\n 𝗦𝗜𝗚𝗠𝗔 𝗦𝗣𝗔𝗠 𝗕𝗢𝗧 𝗗𝗘𝗣𝗟𝗢𝗬𝗘𝗗 𝗦𝗨𝗖𝗖𝗘𝗦𝗦𝗙𝗨𝗟𝗟𝗬⚡\n𝗠𝘆 𝗠𝗮𝘀𝘁𝗲𝗿 ---> 𝗦𝗜𝗚𝗠𝗔 (@xXxxSigmaxxXx)")


async def main():
    clients = [X1, X2, X3, X4, X5, X6, X7, X8, X9, X10]
    active = [c for c in clients if not isinstance(c, _DummyClient)]
    if not active:
        print("No active bot clients. Please set at least BOT_TOKEN.")
        return
    print(f"{len(active)} bot(s) running.")
    await asyncio.gather(*[c.run_until_disconnected() for c in active])


loop = asyncio.get_event_loop()
loop.run_until_complete(main())
