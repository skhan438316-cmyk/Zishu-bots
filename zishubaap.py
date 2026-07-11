 from telethon import TelegramClient, events
import asyncio

# --- CONFIGURATION ---
API_ID = 33897667  # Apna API ID
API_HASH = '866a2cc04cb6d1e6c55ce15429ec009f' # Apna API HASH

# Aapke original 16 base texts
BASE_TEXTS = [
    "ABIR TERI MAA KA BHOSDA RANDIKE 😂💯",
    "ABIR TERI MAA RANDI CHINAL 🤡",
    "ABIR TERI MAA KE BHOSDE PE DARK PAPA LIKH 👻👑",
    "ABIR TERI MAA KA CHUDAI SONG BANADU KY 😂😭",
    "ABIR LUND CHUS BADA HO 😹",
    "ABIR TERI MAA NU DITA LUN 😹💯",
    "ABIR UTH RANDIKE LADKE 😂🔥",
    "ABIR BIHARI TERI MAA KE BHOSDE PE CEMENT DAL 😂😂🔥",
    "ABIR RANDIKE TERI CHUDAI NY RUKEGI 🦦",
    "ABIR MC LUND CHUS DARK AIZEN PAPA KA🧏🏻‍♂️",
    "ABIR RANDIKE TERI MAA KA BHOSDA DIKHA CHAL 😂😂😂🔥",
    "ABIR TERI MAA KE BOOBS PE DARK DADDY LIKH CHAL 😹👑",
    "ABIR BAHUT CHUDAI HOGI TERI 🤸🏻‍♂️",
    "ABIR UTH RANDIKE MAR MAT 😹😹🔥",
    "ABIR GULAM APNI MAA KESE CHUDWA RAHA TU 😹🔥🤸🏻‍♂️😹🔥🤸🏻‍♂️",
    "ABIR APNI MAA KE NUDES DE DARK PAPA KO😌"
]

muted_users = set()
loop_running = False
# ---------------------

client = TelegramClient('session_name', API_ID, API_HASH)

print("🚀 Mega Script Active! Speed: 0.01s")
print("Commands: !target [name] | !chud [text] | !stop | !mute [reply/@user/ID] | !unmute [reply/@user/ID]")

# --- 1. DYNAMIC TARGET LOOP (!target) ---
@client.on(events.NewMessage(pattern=r'!target\s+(.*)', outgoing=True))
async def dynamic_target(event):
    global loop_running
    replied_to = await event.get_reply_message()
    if not replied_to: return

    new_name = event.pattern_match.group(1).strip()
    await event.delete()
    
    custom_texts = [t.replace("ABIR", new_name.upper()) for t in BASE_TEXTS]
    loop_running = True
    target_msg_id = replied_to.id
    
    while loop_running:
        for text in custom_texts:
            if not loop_running: break
            try:
                await client.send_message(event.chat_id, text, reply_to=target_msg_id)
                await asyncio.sleep(0.01)
            except:
                await asyncio.sleep(4)

# --- 2. SINGLE TEXT SLIDE LOOP (!chud) ---
@client.on(events.NewMessage(pattern=r'!chud\s+(.*)', outgoing=True))
async def single_slide(event):
    global loop_running
    replied_to = await event.get_reply_message()
    if not replied_to: return

    custom_single_text = event.pattern_match.group(1).strip()
    await event.delete()
    
    loop_running = True
    target_msg_id = replied_to.id
    
    while loop_running:
        if not loop_running: break
        try:
            await client.send_message(event.chat_id, custom_single_text, reply_to=target_msg_id)
            await asyncio.sleep(0.01)
        except:
            await asyncio.sleep(4)

# --- 3. STOP LOOP ---
@client.on(events.NewMessage(pattern='!stop', outgoing=True))
async def stop_loop(event):
    global loop_running
    loop_running = False
    await event.edit("🛑 Loop Stopped.")
    await asyncio.sleep(1)
    await event.delete()

# --- 4. MUTE COMMAND (Reply / Username / User ID) ---
@client.on(events.NewMessage(pattern=r'!mute(\s+.*)?', outgoing=True))
async def mute_user(event):
    user_id = None
    args = event.pattern_match.group(1)
    reply = await event.get_reply_message()
    
    if args:
        target = args.strip()
        if target.isdigit():
            user_id = int(target)
        else:
            try:
                user_entity = await event.client.get_entity(target)
                user_id = user_entity.id
            except Exception as e:
                await event.edit(f"❌ User nahi mila: {e}")
                await asyncio.sleep(2)
                await event.delete()
                return
    elif reply:
        user_id = reply.sender_id
        
    if user_id:
        muted_users.add(user_id)
        await event.edit(f"✅ Target Muted (ID: {user_id}).")
    else:
        await event.edit("❌ Reply, Username ya ID daalna zaroori hai!")
        
    await asyncio.sleep(1)
    await event.delete()

# --- 5. UNMUTE COMMAND (Reply / Username / User ID) ---
@client.on(events.NewMessage(pattern=r'!unmute(\s+.*)?', outgoing=True))
async def unmute_user(event):
    user_id = None
    args = event.pattern_match.group(1)
    reply = await event.get_reply_message()
    
    if args:
        target = args.strip()
        # ID check karne ka same logic yahan bhi hai
        if target.isdigit():
            user_id = int(target)
        else:
            try:
                user_entity = await event.client.get_entity(target)
                user_id = user_entity.id
            except Exception as e:
                await event.edit(f"❌ User nahi mila: {e}")
                await asyncio.sleep(2)
                await event.delete()
                return
    elif reply:
        user_id = reply.sender_id
        
    if user_id:
        if user_id in muted_users:
            muted_users.remove(user_id)
            await event.edit(f"🔓 Target Unmuted (ID: {user_id}).")
        else:
            await event.edit("❓ Yeh ID mute list mein nahi hai.")
    else:
        await event.edit("❌ Reply, Username ya ID daalna zaroori hai!")
        
    await asyncio.sleep(1)
    await event.delete()

# --- 6. AUTO-DELETE LOGIC ---
@client.on(events.NewMessage(incoming=True))
async def auto_del(event):
    if event.sender_id in muted_users:
        try: await event.delete()
        except: pass

with client:
    client.run_until_disconnected()