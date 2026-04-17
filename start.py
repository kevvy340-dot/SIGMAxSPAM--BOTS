# © @ITSZSHUKLA
from telethon import __version__, events, Button
from config import X1, X2, X3, X4, X5, X6, X7, X8, X9, X10


START_BUTTON = [
    [
        Button.inline("𝗛𝗘𝗟𝗣 𝗔𝗡𝗗 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦", data="help_back")
    ],
    [
        Button.url("𝗨𝗣𝗗𝗔𝗧𝗘𝗦", "https://t.me/MALDAR_SHADA"),
        Button.url("𝗦𝗨𝗣𝗣𝗢𝗥𝗧", "https://t.me/punjabichattinggroup0001")
    ],
    [
        Button.url("𝗦𝗜𝗚𝗠𝗔", "https://t.me/xxxxSigmaxxxx"),
        Button.url("𝗥𝗘𝗣𝗢", "https://github.com/itzshukla/STRANGER-SPAM-X/fork")
    ],
    [
        Button.url("𝗝𝗢𝗜𝗡 𝗙𝗢𝗥 𝗦𝗨𝗗𝗢", "https://t.me/xxxxSigmaxxxx")
    ],
    [
        Button.url("👨‍💻 𝗗𝗘𝗩𝗘𝗟𝗢𝗣𝗘𝗥", "https://t.me/X_LUBANA06")
    ]
]


@X1.on(events.NewMessage(pattern="/start"))
@X2.on(events.NewMessage(pattern="/start"))
@X3.on(events.NewMessage(pattern="/start"))
@X4.on(events.NewMessage(pattern="/start"))
@X5.on(events.NewMessage(pattern="/start"))
@X6.on(events.NewMessage(pattern="/start"))
@X7.on(events.NewMessage(pattern="/start"))
@X8.on(events.NewMessage(pattern="/start"))
@X9.on(events.NewMessage(pattern="/start"))
@X10.on(events.NewMessage(pattern="/start"))
async def start(event):
    if event.is_private:
        ShuklaBot = await event.client.get_me()
        bot_name = ShuklaBot.first_name
        bot_id = ShuklaBot.id
        TEXT = f"**•┈┈─┈┈─┈┈─┈┈─┈┈─┈┈─┈┈•\n❍ 𝗛𝗘𝗬 ‣ [{event.sender.first_name}](tg://user?id={event.sender.id}),\n•┈┈─┈┈─┈┈─┈┈─┈┈─┈┈─┈┈•\n❍ 𝗜 𝗔𝗠 ‣ [{bot_name}](tg://user?id={bot_id})\n•┈┈─┈┈─┈┈─┈┈─┈┈─┈┈─┈┈•\n● ɪ ᴀᴍ ᴠᴇʀʏ ᴘᴏᴡᴇʀғᴜʟ sᴘᴀᴍ ʙᴏᴛ ●\n•┈┈─┈┈─┈┈─┈┈─┈┈─┈┈─┈┈•\n⊚ ᴜɴʟɪᴍɪᴛᴇᴅ ʀᴀɪᴅ\n⊚ ᴜɴʟɪᴍɪᴛᴇᴅ sᴘᴀᴍ \n•┈┈─┈┈─┈┈─┈┈─┈┈─┈┈─┈┈•\n⦿ 24x7 ʀᴜɴ|[sᴛʀᴀɴɢᴇʀ](https://t.me/punjabichattinggroup0001)\n•┈┈─┈┈─┈┈─┈┈─┈┈─┈┈─┈┈•\n👨‍💻 𝗗𝗘𝗩𝗘𝗟𝗢𝗣𝗘𝗗 𝗕𝗬 ‣ [@xxxxSigmaxxxx](https://t.me/xxxxSigmaxxxx)\n•┈┈─┈┈─┈┈─┈┈─┈┈─┈┈─┈┈•**"
        try:
            await event.client.send_file(
                event.chat_id,
                "https://i.ibb.co/HDDG1Ncf/file-00000000bf7c720baf966222c21a0c61.png",
                caption=TEXT,
                buttons=START_BUTTON
            )
        except Exception:
            await event.client.send_message(
                event.chat_id,
                TEXT,
                buttons=START_BUTTON
            )