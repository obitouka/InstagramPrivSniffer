"""
Copyright (c) 2025 obitouka
See the file 'LICENSE' for copying permission
"""

from lib.version import __version__
from utils.colorPrinter import *

logoCOLOR = GREEN
instagramCOLOR = MAGENTA
privSnifferCOLOR = RED

ver = CYAN + ITALIC + __version__ + ITALIC_OFF + CYAN + privSnifferCOLOR
name = ORANGE
m = RED + "@" + logoCOLOR  # magnify symbol
d = RED + "X" + logoCOLOR  # dot symbol

logo = fr"""{logoCOLOR}
1010101010101010101010101
1 --------------------- 1
0 ||  0101010101010  || 0	{instagramCOLOR} ___ _   _ ____ _____   _     ____ ____      _    __  __                        {logoCOLOR}    
1 ||  1010101010{d}10  || 1	{instagramCOLOR}|_ _| \ | / ___|_   _| / \   / ___|  _  \   / \  |  \/  |        {name}{"{O}"}{logoCOLOR}
0 ||  01010***10101  || 0	{instagramCOLOR} | ||  \| \___ \ | |  / _ \ | |  _| |_) |  / _ \ | |\/| |        {name}{"{B}"}{logoCOLOR}
1 ||  101*=====*101  || 1	{instagramCOLOR} | || |\  |___) || | / ___ \| |_| |  _ <  / ___ \| |  | |        {name}{"{I}"}{logoCOLOR}
0 ||  010*=====*101  || 0	{instagramCOLOR}|___|_| \_|____/ |_|/_/ {RED}__{MAGENTA}\_\\____|_| \_\/_/ {RED}__{MAGENTA}\_\_|  |_|        {name}{"{T}"}{logoCOLOR}
1 ||  1010*===*1010  || 1	{privSnifferCOLOR}|  _ \ _ __(_)_   _    / ___|_ __  (_) / _| / _| ___  _ __       {name}{"{O}"}{logoCOLOR}
0 ||  01*=====*     *|| 0	{privSnifferCOLOR}| |_) | '__| \ \ / /   \___ \ '_ \ | || |_ | |_ / _ \| '__|      {name}{"{U}"}{logoCOLOR}
1 ||  1*======   {m}   || 1	{privSnifferCOLOR}|  __/| |  | |\ V /     ___) | | | | ||  _||  _|  __/| |         {name}{"{K}"}{logoCOLOR}
0 ||  *=======*     *|| 0	{privSnifferCOLOR}|_|   |_|  |_| \_/{ver}|____/|_| |_|_||_|  |_|  \___||_|         {name}{"{A}"}{logoCOLOR}
1 ||  *===========*  *| 1
0 ------------------*  01
1010101010101010101010101
"""

# Change "=" color to your desired color
logo = logo.replace("=", f"{RED}={logoCOLOR}")

logo = logo.replace("*", f"{DARK_GRAY_EX}*{logoCOLOR}")

TG_CHANNEL_URL = "https://t.me/+FqNdm-eBaus0OWRh"
TG_LINK = f"\033]8;;{TG_CHANNEL_URL}\033\\{LIGHT_BLUE_EX}{UNDERLINE}Telegram Channel{RESET}\033]8;;\033\\"

def printBanner():
    try:
        colorPrint(BOLD, BLINK, logo, RESET)
    except:
        colorPrint(BOLD, logo, RESET)

    colorPrint(YELLOW, f"+------------------------------------------------------------------------------------------------------------------+")
    colorPrint(LIGHT_YELLOW_EX, BOLD, "[WEB] Use on Mobile & PC — Zero Setup:")
    colorPrint(LIGHT_YELLOW_EX, " • ", RED, "Private:", LIGHT_YELLOW_EX, " Collaborated posts & 20-80 following list")
    colorPrint(LIGHT_YELLOW_EX, " • ", GREEN, "Public:", LIGHT_YELLOW_EX, " Anonymous stories")
    colorPrint(LIGHT_YELLOW_EX, " • ", TG_LINK, LIGHT_YELLOW_EX, " -> ", CYAN, TG_CHANNEL_URL)
    colorPrint(YELLOW, f"+------------------------------------------------------------------------------------------------------------------+\n")
    print("\n")
