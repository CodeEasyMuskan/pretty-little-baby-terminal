import time
import random
import os

# ------------------------------
# LYRICS + EMOJIS
# ------------------------------
lyrics = [
    "Pretty little baby ❣",
    "Yeah yeah ♡",
    "Pretty little baby ✧",
    "Yeah yeah ✦",
    "Pretty little baby ♥",
    "You say that maybe ❣",
    "You'll be thinking of me ♡",
    "And try to love me ✧",
    "Pretty little baby ❤",
    "I'm hoping that you do ❣"
]

# ------------------------------
# EMOJI COLORS
# ------------------------------
emoji_colors = [
    "\033[91m",  # Red
    "\033[92m",  # Green
    "\033[93m",  # Yellow
    "\033[94m",  # Blue
    "\033[95m",  # Magenta (Pink)
    "\033[96m",  # Cyan
]

reset = "\033[0m"
white = "\033[97m"
pink = "\033[95m"  # Now Playing pink

# ------------------------------
# CLEAR TERMINAL
# ------------------------------
os.system("cls" if os.name == "nt" else "clear")

# ------------------------------
# NOW PLAYING EFFECT (Pink)
# ------------------------------
now_playing = "Now Playing: Pretty Little Baby 🎵"
for c in now_playing:
    print(pink + c, end="", flush=True)
    time.sleep(0.05)
print("\n\n")

# ------------------------------
# PRINT LYRICS LINE BY LINE
# ------------------------------
for line in lyrics:
    parts = line.rsplit(" ", 1)  # Split last word (emoji)
    text = parts[0] + " "
    emoji = parts[1] if len(parts) > 1 else ""
    color = random.choice(emoji_colors)
    print(white + text + color + emoji + reset)
    time.sleep(0.8)
