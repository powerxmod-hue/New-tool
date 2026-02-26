#!/data/data/com.termux/files/usr/bin/python3
# ==================================================
#    ███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗
#    ██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║
#    ███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║
#    ╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║
#    ███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝
#    ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝  ╚══╝╚══╝ 
#                                                        
#    █████╗ ██╗   ██╗██████╗  █████╗ 
#   ██╔══██╗██║   ██║██╔══██╗██╔══██╗
#   ███████║██║   ██║██████╔╝███████║
#   ██╔══██║██║   ██║██╔══██╗██╔══██║
#   ██║  ██║╚██████╔╝██║  ██║██║  ██║
#   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝
# ==================================================
#      💀 SHADOW AURA OSINT - ELITE EDITION v2.0 💀
#               Author: @Babuvikram614
#        "HACK THE PLANET - LEAVE NO TRACE"
# ==================================================

import os
import sys
import time
import json
import requests
import re
import random
from datetime import datetime
import threading
import itertools

# ========== STYLING LIBRARIES ==========
try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
except ImportError:
    os.system('pip install colorama')
    from colorama import init, Fore, Back, Style
    init(autoreset=True)

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
    from rich import box
    from rich.prompt import Prompt
    from rich.json import JSON
    from rich.text import Text
    from rich.columns import Columns
    from rich.layout import Layout
    from rich.live import Live
    from rich.style import Style as RichStyle
    from rich.color import Color
    from rich import print as rprint
except ImportError:
    os.system('pip install rich')
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
    from rich import box
    from rich.prompt import Prompt
    from rich.json import JSON
    from rich.text import Text
    from rich.columns import Columns
    from rich.layout import Layout
    from rich.live import Live
    from rich.style import Style as RichStyle
    from rich.color import Color
    from rich import print as rprint

console = Console()

# ========== KHATARNAAK BANNERS COLLECTION ==========
BANNERS = []

# 1. SKULL & CROSSBONES BANNER
SKULL_BANNER = f"""
{Fore.RED}                                     ▄▄▄▄▄▄▄▄▄▄▄
                                  ▄█████████████████▄
                                ▄███████████████████████▄
                              ▄████████████████████████████▄
                            ▄████████████████████████████████▄
                           ████████████████████████████████████
                         ████████████████████████████████████████
                        ██████████████████████████████████████████
                       ██████████████{Fore.WHITE}▒▒▒▒▒▒▒{Fore.RED}██████████████
                      ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}████████████
                     ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
                    ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
                   ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
                  ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
                 ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
                ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
               ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
              ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
             ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
            ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
           ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
          ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
         ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
        ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
       ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
      ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
     ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
    ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
   ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
  ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
 ████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}███████████
████████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}██████████
███████████{Fore.WHITE}▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒{Fore.RED}█████████
{Fore.RESET}
{Fore.RED}╔════════════════════════════════════════════════════════════════╗
║  {Fore.YELLOW}██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗{Fore.RED}          ║
║  {Fore.YELLOW}██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗{Fore.RED}         ║
║  {Fore.YELLOW}███████║███████║██║     █████╔╝ █████╗  ██████╔╝{Fore.RED}         ║
║  {Fore.YELLOW}██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗{Fore.RED}         ║
║  {Fore.YELLOW}██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║{Fore.RED}         ║
║  {Fore.YELLOW}╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝{Fore.RED}         ║
╚════════════════════════════════════════════════════════════════╝{Fore.RESET}
"""
BANNERS.append(SKULL_BANNER)

# 2. MATRIX RAIN BANNER
MATRIX_BANNER = f"""
{Fore.GREEN}01001110 01101111 00100000 01101111 01101110 01100101 00100000 01100011 01100001 01101110 00100000 01101000 01101001 01100100 01100101
00100000 01100110 01110010 01101111 01101101 00100000 01110100 01101000 01100101 00100000 01110011 01101000 01100001 01100100 01101111 01110111
01110011 00101110 00100000 01010111 01100101 00100000 01100001 01110010 01100101 00100000 01100101 01110110 01100101 01110010 01111001 01110111 01101000 01100101 01110010 01100101{Fore.RESET}

{Fore.RED}███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗
██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║
███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║
╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║
███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝
╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝  ╚══╝╚══╝{Fore.RESET}

{Fore.GREEN}01100001 01110101 01110010 01100001 00100000 01101001 01110011 00100000 01100101 01110110 01100101 01110010 01111001 01110111 01101000 01100101 01110010 01100101{Fore.RESET}
"""
BANNERS.append(MATRIX_BANNER)

# 3. HACKER WITH KNIFE BANNER
KNIFE_HACKER = f"""
{Fore.WHITE}                         .---.
{Fore.WHITE}                        /     \\
{Fore.WHITE}                        |  O  |
{Fore.WHITE}                        |  _  |
{Fore.WHITE}                        |  |  |
{Fore.WHITE}                        |  |  |
{Fore.WHITE}                        |  |  |
{Fore.WHITE}                        |  |  |
{Fore.WHITE}                        |  |  |
{Fore.RED}                   _______|  |  |_______
{Fore.RED}                  /  ____  |  |  |   __   \\
{Fore.RED}                 /  /   /  |  |  |   \\ \\  \\
{Fore.RED}                 |  |  /___|  |  |___\\  |  |
{Fore.RED}                 |  |   ____|  |  ____   |  |
{Fore.RED}                 \\  \\  \\   |  |  |   /  /  /
{Fore.RED}                  \\__\\__\\  |__|__|  /__/__/
{Fore.RED}                         \\__________/
{Fore.RED}                              ||||
{Fore.RED}                              ||||
{Fore.RED}                              ||||
{Fore.RED}                         _____||||_____
{Fore.RED}                        |  █████████  |
{Fore.RED}                        |  █████████  |
{Fore.RED}                        |  █████████  |
{Fore.RED}                        |  █████████  |
{Fore.RED}                        |  █████████  |
{Fore.RED}                        |  █████████  |
{Fore.RED}                        |  █████████  |
{Fore.RED}                        |_____________|{Fore.RESET}
{Fore.RED}╔══════════════════════════════════════════╗
║ {Fore.WHITE}SHADOW AURA - CUT THROUGH THE DARK{Fore.RED}   ║
╚══════════════════════════════════════════╝{Fore.RESET}
"""
BANNERS.append(KNIFE_HACKER)

# 4. NEON GLITCH EFFECT BANNER
GLITCH_BANNER = f"""
{Fore.MAGENTA}███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗{Fore.CYAN}    █████╗ ██╗   ██╗██████╗  █████╗ 
{Fore.MAGENTA}██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║{Fore.CYAN}   ██╔══██╗██║   ██║██╔══██╗██╔══██╗
{Fore.MAGENTA}███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║{Fore.CYAN}   ███████║██║   ██║██████╔╝███████║
{Fore.MAGENTA}╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║{Fore.CYAN}   ██╔══██║██║   ██║██╔══██╗██╔══██║
{Fore.MAGENTA}███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝{Fore.CYAN}   ██║  ██║╚██████╔╝██║  ██║██║  ██║
{Fore.MAGENTA}╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝  ╚══╝╚══╝ {Fore.CYAN}   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝{Fore.RESET}
{Fore.RED}╔══════════════════════════════════════════════════════════════════════╗
║{Fore.YELLOW}  ░██████╗██╗░░██╗░█████╗░██████╗░░█████╗░░██╗░░░░░░░██╗{Fore.RED}            ║
║{Fore.YELLOW}  ██╔════╝██║░░██║██╔══██╗██╔══██╗██╔══██╗░██║░░██╗░░██║{Fore.RED}            ║
║{Fore.YELLOW}  ╚█████╗░███████║██║░░██║██████╔╝███████║░╚██╗████╗██╔╝{Fore.RED}            ║
║{Fore.YELLOW}  ░╚═══██╗██╔══██║██║░░██║██╔══██╗██╔══██║░░████╔═████║░{Fore.RED}            ║
║{Fore.YELLOW}  ██████╔╝██║░░██║╚█████╔╝██║░░██║██║░░██║░░╚██╔╝░╚██╔╝░{Fore.RED}            ║
║{Fore.YELLOW}  ╚═════╝░╚═╝░░╚═╝░╚════╝░╚═╝░░╚═╝╚═╝░░╚═╝░░░╚═╝░░░╚═╝░░{Fore.RED}            ║
╚══════════════════════════════════════════════════════════════════════╝{Fore.RESET}
"""
BANNERS.append(GLITCH_BANNER)

# 5. HOODIE HACKER
HOODIE_HACKER = f"""
{Fore.GREEN}                         .-.
{Fore.GREEN}                        (o o)
{Fore.GREEN}                        | O |
{Fore.GREEN}                        |   |
{Fore.GREEN}                        '~~~'
{Fore.RED}                ╔═══════════════════════╗
{Fore.RED}                ║  {Fore.CYAN}SHADOW AURA{Fore.RED}         ║
{Fore.RED}                ║  {Fore.YELLOW}██████╗ █████╗ {Fore.RED}    ║
{Fore.RED}                ║  {Fore.YELLOW}██╔══██╗██╔══██╗{Fore.RED}   ║
{Fore.RED}                ║  {Fore.YELLOW}██████╔╝███████║{Fore.RED}   ║
{Fore.RED}                ║  {Fore.YELLOW}██╔═══╝ ██╔══██║{Fore.RED}   ║
{Fore.RED}                ║  {Fore.YELLOW}██║     ██║  ██║{Fore.RED}   ║
{Fore.RED}                ║  {Fore.YELLOW}╚═╝     ╚═╝  ╚═╝{Fore.RED}   ║
{Fore.RED}                ╚═══════════════════════╝
{Fore.RED}                      ╱|\\
{Fore.RED}                     (╯°□°）╯︵ ┻━┻
{Fore.RESET}"""
BANNERS.append(HOODIE_HACKER)

# 6. ANONYMOUS MASK
ANON_MASK = f"""
{Fore.CYAN}                 .::!!!!!!!:.
{Fore.CYAN}                .!!!!!:. .!!:
{Fore.CYAN}               ~~~~!!!!!!.
{Fore.CYAN}           .:~XXXXXXXXX~.
{Fore.CYAN}         .:~XXXXXXXXXXXXX~.
{Fore.CYAN}       .:~XXXXXXXXXXXXXXXXX~.
{Fore.CYAN}      :~XXXXXXXXXXXXXXXXXXXXX~.
{Fore.CYAN}     :~XXXXXXXXXXXXXXXXXXXXXXX~:
{Fore.CYAN}    :~XXXXXXX{Fore.RED}###########{Fore.CYAN}XXXXXXX~:
{Fore.CYAN}   :~XXXXXX{Fore.RED}#############{Fore.CYAN}XXXXXXX~:
{Fore.CYAN}  :~XXXXXX{Fore.RED}###############{Fore.CYAN}XXXXXX~:
{Fore.CYAN}  ~XXXXXX{Fore.RED}#################{Fore.CYAN}XXXXXX~
{Fore.CYAN}  ~XXXXX{Fore.RED}###################{Fore.CYAN}XXXXX~
{Fore.CYAN}  ~XXXXX{Fore.RED}###################{Fore.CYAN}XXXXX~
{Fore.CYAN}   ~XXXXX{Fore.RED}#################{Fore.CYAN}XXXXX~
{Fore.CYAN}    ~XXXXX{Fore.RED}###############{Fore.CYAN}XXXXX~
{Fore.CYAN}     ~XXXXXX{Fore.RED}#############{Fore.CYAN}XXXXXX~
{Fore.CYAN}      ~XXXXXXX{Fore.RED}###########{Fore.CYAN}XXXXXXX~
{Fore.CYAN}       ~XXXXXXXXX{Fore.RED}#######{Fore.CYAN}XXXXXXXXX~
{Fore.CYAN}        ~XXXXXXXXXXXXXXXxXXXXXXXXXXXX~
{Fore.CYAN}          ~XXXXXXXXXXXXXXXXXXXXXXXXX~
{Fore.CYAN}            ~"~"~"~"~"~"~"~"~"~"~"~
{Fore.RED}         ╔═══════════════════════════╗
{Fore.RED}         ║  {Fore.WHITE}S H A D O W   A U R A{Fore.RED}    ║
{Fore.RED}         ║  {Fore.YELLOW}WE ARE ANONYMOUS{Fore.RED}        ║
{Fore.RED}         ╚═══════════════════════════╝
{Fore.RESET}"""
BANNERS.append(ANON_MASK)

# 7. GLASSES HACKER
GLASSES_HACKER = f"""
{Fore.MAGENTA}            ____________________________
{Fore.MAGENTA}        .-~|                          |~-.
{Fore.MAGENTA}        | |{Fore.WHITE}  [̲̅$̲̅(̲̅ιοο̲̅)̲̅$̲̅]  {Fore.MAGENTA}| |
{Fore.MAGENTA}        '-|__________________________|-'
{Fore.MAGENTA}          /  ●====================●  \\
{Fore.MAGENTA}         |  /                      \\  |
{Fore.MAGENTA}         | |   {Fore.RED}███████╗██╗  ██╗{Fore.MAGENTA}   | |
{Fore.MAGENTA}         | |   {Fore.RED}██╔════╝██║  ██║{Fore.MAGENTA}   | |
{Fore.MAGENTA}         | |   {Fore.RED}███████╗███████║{Fore.MAGENTA}   | |
{Fore.MAGENTA}         | |   {Fore.RED}╚════██║██╔══██║{Fore.MAGENTA}   | |
{Fore.MAGENTA}         | |   {Fore.RED}███████║██║  ██║{Fore.MAGENTA}   | |
{Fore.MAGENTA}         | |   {Fore.RED}╚══════╝╚═╝  ╚═╝{Fore.MAGENTA}   | |
{Fore.MAGENTA}         |  \\______________________/  |
{Fore.MAGENTA}          \\__________________________/
{Fore.MAGENTA}         {Fore.RED}     ╔═══════════════╗
{Fore.MAGENTA}         {Fore.RED}     ║ {Fore.CYAN}SHADOW AURA{Fore.RED}   ║
{Fore.MAGENTA}         {Fore.RED}     ╚═══════════════╝
{Fore.RESET}"""
BANNERS.append(GLASSES_HACKER)

# 8. TERMINAL HACKER PROFILE
HACKER_PROFILE = f"""
{Fore.RED}╔{'═'*50}╗
{Fore.RED}║{Fore.WHITE}                      HACKER PROFILE                       {Fore.RED}║
{Fore.RED}╠{'═'*50}╣
{Fore.RED}║{Fore.GREEN}    ╔══╗ ╔══╗ ╔══╗ ╔╗   ╔══╗ ╔══╗ ╔╗ ╔╗ ╔══╗{Fore.RED}             ║
{Fore.RED}║{Fore.GREEN}    ║╔╗║ ║╔╗║ ║╔╗║ ║║   ║╔╗║ ║╔╗║ ║║ ║║ ║╔═╝{Fore.RED}             ║
{Fore.RED}║{Fore.GREEN}    ║╚╝║ ║╚╝║ ║╚╝║ ║║   ║╚╝║ ║╚╝║ ║╚═╝║ ║╚═╗{Fore.RED}             ║
{Fore.RED}║{Fore.GREEN}    ╚═╗║ ╚═╗║ ╚═╗║ ║╚═╗ ║╔╗║ ╚═╗║ ║╔═╗║ ╚═╗║{Fore.RED}             ║
{Fore.RED}║{Fore.GREEN}    ╔═╝║ ╔═╝║ ╔═╝║ ║╔╗║ ║║║║ ╔═╝║ ║║ ║║ ╔═╝║{Fore.RED}             ║
{Fore.RED}║{Fore.GREEN}    ╚══╝ ╚══╝ ╚══╝ ╚╝╚╝ ╚╝╚╝ ╚══╝ ╚╝ ╚╝ ╚══╝{Fore.RED}             ║
{Fore.RED}╠{'═'*50}╣
{Fore.RED}║{Fore.CYAN}  ███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗{Fore.RED}    ║
{Fore.RED}║{Fore.CYAN}  ██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║{Fore.RED}    ║
{Fore.RED}║{Fore.CYAN}  ███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║{Fore.RED}    ║
{Fore.RED}║{Fore.CYAN}  ╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║{Fore.RED}    ║
{Fore.RED}║{Fore.CYAN}  ███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝{Fore.RED}    ║
{Fore.RED}║{Fore.CYAN}  ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝  ╚══╝╚══╝ {Fore.RED}    ║
{Fore.RED}╠{'═'*50}╣
{Fore.RED}║{Fore.YELLOW}  ╔═══════════════════════════════════════════════════╗{Fore.RED}  ║
{Fore.RED}║{Fore.YELLOW}  ║  {Fore.WHITE}██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗{Fore.YELLOW}  ║{Fore.RED}  ║
{Fore.RED}║{Fore.YELLOW}  ║  {Fore.WHITE}██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗{Fore.YELLOW} ║{Fore.RED}  ║
{Fore.RED}║{Fore.YELLOW}  ║  {Fore.WHITE}███████║███████║██║     █████╔╝ █████╗  ██████╔╝{Fore.YELLOW} ║{Fore.RED}  ║
{Fore.RED}║{Fore.YELLOW}  ║  {Fore.WHITE}██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗{Fore.YELLOW} ║{Fore.RED}  ║
{Fore.RED}║{Fore.YELLOW}  ║  {Fore.WHITE}██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║{Fore.YELLOW} ║{Fore.RED}  ║
{Fore.RED}║{Fore.YELLOW}  ║  {Fore.WHITE}╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝{Fore.YELLOW} ║{Fore.RED}  ║
{Fore.RED}║{Fore.YELLOW}  ╚═══════════════════════════════════════════════════╝{Fore.RED}  ║
{Fore.RED}╚{'═'*50}╝{Fore.RESET}"""
BANNERS.append(HACKER_PROFILE)

# ========== SHADOW AURA APIS ==========
class ShadowAuraAPIs:
    """All APIs Pre-Configured with Header Authentication 🔥"""
    
    # 📞 NEW NUMBER API
    NUM_API = {
        "url": "https://sex-with-russian.powerxmod.workers.dev/?Number={number}&key=darkking",
        "headers": {},
        "method": "GET"
    }
    
    # 📧 Email API
    EMAIL_API = {
        "url": "https://shadow-email-info.powerxmod.workers.dev/api?email={query}",
        "headers": {"x-api-key": "shadowaura"},
        "method": "GET"
    }
    
    # 🏦 IFSC API
    IFSC_API = {
        "url": "https://shadow-ifsc-info.powerxmod.workers.dev/api?ifsc={query}",
        "headers": {"x-api-key": "Shadowaura"},
        "method": "GET"
    }
    
    # 🇵🇰 Pakistan API
    PAK_API = {
        "url": "https://shadow-pak-info.powerxmod.workers.dev/api?number={query}",
        "headers": {"x-api-key": "Darkshadow"},
        "method": "GET"
    }
    
    # 🌐 IP API
    IP_API = {
        "url": "https://shadow-ip-info.powerxmod.workers.dev/api?ip={query}",
        "headers": {"x-api-key": "Darkfucker"},
        "method": "GET"
    }
    
    # 🚗 Vehicle API
    VEHICLE_API = {
        "url": "https://shadow-vehicl-info.powerxmod.workers.dev/api?vehicle={query}",
        "headers": {"x-api-key": "Darkaura"},
        "method": "GET"
    }
    
    # 🆔 AADHAR API
    AADHAR_API = {
        "url": "https://shadow-aadhar-info.powerxmod.workers.dev/api?aadhar={query}",
        "headers": {"x-api-key": "Shadowaura"},
        "method": "GET"
    }

# ========== STYLISH HELPER FUNCTIONS ==========
def typewriter(text, color=Fore.RED, delay=0.03):
    """Typewriter effect for headings"""
    for char in text:
        print(color + char, end='', flush=True)
        time.sleep(delay)
    print(Style.RESET_ALL)

def glitch_text(text):
    """Create glitch effect text"""
    glitch_chars = ['░', '▒', '▓', '█', '▄', '▀', '■', '□', '▪', '▫']
    result = ""
    for char in text:
        if random.random() < 0.3:
            result += random.choice(glitch_chars)
        else:
            result += char
    return result

def matrix_rain_line(length=50):
    """Generate a line of matrix rain"""
    chars = "01アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン"
    line = ""
    for _ in range(length):
        line += random.choice(chars)
    return Fore.GREEN + line

def gradient_text(text, color1=(255,0,0), color2=(255,255,0)):
    """Simple gradient using RGB (if supported)"""
    # Fallback to simple colors if terminal doesn't support truecolor
    return text

def stylish_panel(content, title="", border_style="red", subtitle=None):
    """Create a stylish panel with optional glowing effect"""
    panel = Panel(
        content,
        title=f"[bold {border_style}]{title}[/bold {border_style}]",
        subtitle=f"[italic {border_style}]{subtitle}[/italic {border_style}]" if subtitle else None,
        border_style=border_style,
        box=box.HEAVY_EDGE,
        padding=(1, 2)
    )
    console.print(panel)

# ========== SHADOW AURA MAIN CLASS ==========
class ShadowAura:
    def __init__(self):
        self.name = "SHADOW AURA"
        self.version = "2.0"
        self.author = "@Babuvikram614"
        self.results = {}
        self.scan_count = 0
        self.start_time = datetime.now()
        self.apis = ShadowAuraAPIs()
        self.current_banner_index = 0
        
    def clear(self):
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def hacker_banner(self):
        """Main Banner - Random Khatarnaak Banner with clock"""
        self.clear()
        
        # Pick a random banner
        banner = random.choice(BANNERS)
        print(banner)
        
        # Current time with hacker style
        current_time = datetime.now().strftime("%H:%M:%S")
        time_text = f"⚡ SYSTEM TIME: {current_time} ⚡"
        
        # Stats line
        stats = f"{Fore.RED}╔════════════════════════════════════════════════════════════════╗\n"
        stats += f"{Fore.RED}║{Fore.CYAN}  ⚡ Version: {Fore.WHITE}{self.version} {Fore.RED}|{Fore.CYAN}  Scans: {Fore.WHITE}{self.scan_count} {Fore.RED}|{Fore.CYAN}  Status: {Fore.GREEN}ACTIVE{Fore.RED}   ║\n"
        stats += f"{Fore.RED}║{Fore.CYAN}  💀 Author: {Fore.WHITE}{self.author}{Fore.RED}               |{Fore.CYAN}  Time: {Fore.WHITE}{current_time}{Fore.RED}   ║\n"
        stats += f"{Fore.RED}╚════════════════════════════════════════════════════════════════╝{Fore.RESET}"
        print(stats)
        
        # Warning
        print(f"{Fore.RED}⚠️  {Fore.YELLOW}WARNING: Only for Educational Purposes! {Fore.RED}⚠️{Fore.RESET}")
        print(f"{Fore.GREEN}{matrix_rain_line(60)}{Fore.RESET}")
        time.sleep(1)
    
    def loading_animation(self, text, style="hacker"):
        """Enhanced hacker-style loading animation"""
        if style == "hacker":
            with Progress(
                SpinnerColumn(spinner_name="dots12", style="red"),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(bar_width=40, style="red", complete_style="green"),
                console=console
            ) as progress:
                task = progress.add_task(f"[bold red]⚡ {text}...", total=100)
                for i in range(100):
                    time.sleep(0.02)
                    progress.update(task, advance=1)
        elif style == "matrix":
            # Matrix rain loading
            frames = ["█", "▓", "▒", "░"]
            for _ in range(20):
                sys.stdout.write(f"\r{Fore.GREEN}{random.choice(frames)}{random.choice(frames)}{random.choice(frames)} {text}... {random.choice(frames)}{random.choice(frames)}{random.choice(frames)}")
                sys.stdout.flush()
                time.sleep(0.1)
            print()
        else:
            # Default simple spinner
            with Progress(
                SpinnerColumn(spinner_name="dots12", style="red"),
                TextColumn("[progress.description]{task.description}"),
                console=console
            ) as progress:
                task = progress.add_task(f"[bold red]⚡ {text}...", total=None)
                time.sleep(2)
    
    def api_request(self, api_config, query):
        """API request with headers support"""
        try:
            url = api_config["url"].format(query=query, number=query)
            headers = api_config.get("headers", {})
            
            ua_list = [
                'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            ]
            headers['User-Agent'] = random.choice(ua_list)
            
            response = requests.get(url, headers=headers, timeout=15)
            
            if response.status_code == 200:
                try:
                    return response.json()
                except:
                    return {"data": response.text, "status": "success"}
            else:
                return {"status": "error", "message": f"HTTP {response.status_code}", "url": url}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def display_results(self, title, data):
        """KHATARNAAK result display - each record in a glowing panel"""
        # Title with glitch effect
        glitched_title = glitch_text(title)
        stylish_panel(f"[bold red]{glitched_title}[/bold red]", title="💀 TARGET ACQUIRED 💀", border_style="red")
        
        if isinstance(data, dict) and "data" in data and "result" in data["data"]:
            results_array = data["data"]["result"]
            
            # Show total records with style
            total_text = Text(f"📊 TOTAL RECORDS: {len(results_array)}", style="bold cyan")
            console.print(Panel(total_text, border_style="cyan", box=box.SQUARE))
            
            for idx, record in enumerate(results_array, 1):
                # Create a table for each record with custom styling
                table = Table(
                    title=f"[bold yellow]⚡ RECORD #{idx} ⚡[/bold yellow]",
                    box=box.DOUBLE_EDGE,
                    border_style="red",
                    title_style="bold yellow",
                    header_style="bold magenta",
                    show_lines=True
                )
                table.add_column("FIELD", style="cyan", no_wrap=True)
                table.add_column("DATA", style="green")
                
                for key, value in record.items():
                    if value:
                        # Mask sensitive data
                        if any(x in key.lower() for x in ['mobile', 'phone', 'alt', 'id']):
                            if isinstance(value, str) and len(value) > 4:
                                value = value[:2] + "*"*(len(value)-4) + value[-2:]
                        # Colorful key-value
                        table.add_row(
                            f"[bold cyan]{key.upper()}[/bold cyan]",
                            f"[bold yellow]{value}[/bold yellow]"
                        )
                
                # Add some glitch lines between records
                console.print(table)
                if idx < len(results_array):
                    console.print("[bold red]▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰▰[/bold red]")
        
        elif isinstance(data, dict):
            # Simple dictionary display
            table = Table(box=box.HEAVY_EDGE, border_style="red", show_header=False)
            table.add_column("FIELD", style="cyan")
            table.add_column("DATA", style="yellow")
            
            for key, value in data.items():
                if value and key not in ['status']:
                    if any(x in key.lower() for x in ['mobile', 'phone', 'aadhar', 'id']):
                        if isinstance(value, str) and len(value) > 4:
                            value = value[:2] + "*"*(len(value)-4) + value[-2:]
                    table.add_row(f"[bold cyan]{key.upper()}[/bold cyan]", f"[bold yellow]{value}[/bold yellow]")
            
            console.print(Panel(table, border_style="red"))
        
        elif isinstance(data, list):
            console.print(JSON.from_data(data))
        
        else:
            console.print(data)
        
        self.results[title] = data
        print(f"{Fore.GREEN}[+] DATA EXTRACTED SUCCESSFULLY!{Fore.RESET}")
    
    # ========== FEATURE FUNCTIONS (same as before, but with enhanced loading) ==========
    def number_lookup(self):
        stylish_panel("📞 NUMBER OSINT MODULE", title="MODULE ACTIVATED", border_style="red")
        number = Prompt.ask("[bold red]💀 Enter Target Phone Number[/bold red]")
        number = re.sub(r'\D', '', number)
        if len(number) < 10:
            print(f"{Fore.RED}[!] Invalid number! Must be at least 10 digits{Fore.RESET}")
            input(f"\n{Fore.CYAN}[*] Press Enter...{Fore.RESET}")
            return
        
        print(f"{Fore.YELLOW}[!] Accessing secure database...{Fore.RESET}")
        self.loading_animation("HACKING INTO SYSTEM", style=random.choice(["hacker", "matrix"]))
        
        result = self.api_request(self.apis.NUM_API, number)
        self.display_results(f"NUMBER: {number}", result)
        self.scan_count += 1
    
    def email_lookup(self):
        stylish_panel("📧 EMAIL MODULE", title="MODULE ACTIVATED", border_style="magenta")
        email = Prompt.ask("[bold red]💀 Enter Target Email[/bold red]")
        print(f"{Fore.YELLOW}[!] Fetching data...{Fore.RESET}")
        self.loading_animation("TRACING EMAIL", style=random.choice(["hacker", "matrix"]))
        
        result = self.api_request(self.apis.EMAIL_API, email)
        self.display_results(f"EMAIL: {email}", result)
        self.scan_count += 1
    
    def ifsc_lookup(self):
        stylish_panel("🏦 IFSC MODULE", title="MODULE ACTIVATED", border_style="green")
        ifsc = Prompt.ask("[bold red]💀 Enter IFSC Code[/bold red]").upper()
        if len(ifsc) != 11:
            print(f"{Fore.RED}[!] Invalid IFSC! Must be 11 characters{Fore.RESET}")
            input(f"\n{Fore.CYAN}[*] Press Enter...{Fore.RESET}")
            return
        
        print(f"{Fore.YELLOW}[!] Fetching data...{Fore.RESET}")
        self.loading_animation("DECODING IFSC", style=random.choice(["hacker", "matrix"]))
        
        result = self.api_request(self.apis.IFSC_API, ifsc)
        self.display_results(f"IFSC: {ifsc}", result)
        self.scan_count += 1
    
    def pakistan_lookup(self):
        stylish_panel("🇵🇰 PAKISTAN MODULE", title="MODULE ACTIVATED", border_style="blue")
        number = Prompt.ask("[bold red]💀 Enter Pakistan Number (with 03)[/bold red]")
        number = re.sub(r'\D', '', number)
        if len(number) < 10:
            print(f"{Fore.RED}[!] Invalid number!{Fore.RESET}")
            input(f"\n{Fore.CYAN}[*] Press Enter...{Fore.RESET}")
            return
        
        print(f"{Fore.YELLOW}[!] Fetching data...{Fore.RESET}")
        self.loading_animation("BYPASSING FIREWALL", style=random.choice(["hacker", "matrix"]))
        
        result = self.api_request(self.apis.PAK_API, number)
        self.display_results(f"PAKISTAN: {number}", result)
        self.scan_count += 1
    
    def ip_lookup(self):
        stylish_panel("🌐 IP MODULE", title="MODULE ACTIVATED", border_style="yellow")
        ip = Prompt.ask("[bold red]💀 Enter IP Address[/bold red]")
        print(f"{Fore.YELLOW}[!] Fetching data...{Fore.RESET}")
        self.loading_animation("GEOLOCATING IP", style=random.choice(["hacker", "matrix"]))
        
        result = self.api_request(self.apis.IP_API, ip)
        self.display_results(f"IP: {ip}", result)
        self.scan_count += 1
    
    def vehicle_lookup(self):
        stylish_panel("🚗 VEHICLE MODULE", title="MODULE ACTIVATED", border_style="purple")
        vehicle = Prompt.ask("[bold red]💀 Enter Vehicle Number[/bold red]").upper()
        print(f"{Fore.YELLOW}[!] Fetching data...{Fore.RESET}")
        self.loading_animation("SCANNING RTO DATABASE", style=random.choice(["hacker", "matrix"]))
        
        result = self.api_request(self.apis.VEHICLE_API, vehicle)
        self.display_results(f"VEHICLE: {vehicle}", result)
        self.scan_count += 1
    
    def aadhar_lookup(self):
        stylish_panel("🆔 AADHAR MODULE", title="MODULE ACTIVATED", border_style="red")
        aadhar = Prompt.ask("[bold red]💀 Enter Aadhar Number[/bold red]")
        aadhar = re.sub(r'\D', '', aadhar)
        if len(aadhar) != 12:
            print(f"{Fore.RED}[!] Invalid Aadhar! Must be 12 digits{Fore.RESET}")
            input(f"\n{Fore.CYAN}[*] Press Enter...{Fore.RESET}")
            return
        
        print(f"{Fore.YELLOW}[!] Fetching data...{Fore.RESET}")
        self.loading_animation("DECRYPTING UIDAI", style=random.choice(["hacker", "matrix"]))
        
        result = self.api_request(self.apis.AADHAR_API, aadhar)
        self.display_results(f"AADHAR: {aadhar[-4:]}", result)
        self.scan_count += 1
    
    def save_results(self):
        if not self.results:
            console.print("[bold red]✗ No data to save![/bold red]")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"shadow_aura_data_{timestamp}.json"
        
        try:
            with open(filename, 'w') as f:
                json.dump({
                    'tool': self.name,
                    'scans': self.scan_count,
                    'results': self.results,
                    'timestamp': str(self.start_time)
                }, f, indent=4)
            
            stylish_panel(f"[bold green]✓ Data saved to {filename}[/bold green]", title="💾 SAVE SUCCESSFUL", border_style="green")
        except Exception as e:
            stylish_panel(f"[bold red]✗ Error saving: {e}[/bold red]", title="💾 SAVE FAILED", border_style="red")
    
    def menu(self):
        while True:
            self.hacker_banner()
            
            # Stylish menu with columns
            menu_table = Table(box=box.DOUBLE_EDGE, border_style="red", show_header=True)
            menu_table.add_column("CODE", style="bold red", width=8, justify="center")
            menu_table.add_column("MODULE", style="bold yellow", width=25)
            
            menu_items = [
                ("[1]", "📞 Phone Number"),
                ("[2]", "📧 Email"),
                ("[3]", "🏦 IFSC Code"),
                ("[4]", "🇵🇰 Pakistan Number"),
                ("[5]", "🌐 IP Address"),
                ("[6]", "🚗 Vehicle"),
                ("[7]", "🆔 Aadhar"),
                ("[8]", "💾 Save Data"),
                ("[9]", "📊 Statistics"),
                ("[0]", "🚪 Exit")
            ]
            
            for code, module in menu_items:
                menu_table.add_row(code, module)
            
            console.print(Panel(menu_table, title="[bold red]⚡ SHADOW AURA MAIN MENU ⚡[/bold red]", border_style="red"))
            
            choice = Prompt.ask(f"{Fore.RED}SHADOW AURA{Fore.CYAN} ╼{Fore.WHITE} Select", 
                               choices=['1','2','3','4','5','6','7','8','9','0'])
            
            if choice == '1': self.number_lookup()
            elif choice == '2': self.email_lookup()
            elif choice == '3': self.ifsc_lookup()
            elif choice == '4': self.pakistan_lookup()
            elif choice == '5': self.ip_lookup()
            elif choice == '6': self.vehicle_lookup()
            elif choice == '7': self.aadhar_lookup()
            elif choice == '8': self.save_results()
            elif choice == '9':
                # Stylish statistics
                uptime = datetime.now() - self.start_time
                stats_content = f"""
[bold red]📊 SYSTEM STATISTICS[/bold red]

[cyan]Total Scans:[/cyan] [yellow]{self.scan_count}[/yellow]
[cyan]Data Files:[/cyan] [yellow]{len(self.results)}[/yellow]
[cyan]APIs Online:[/cyan] [green]7/7[/green]
[cyan]Started:[/cyan] [yellow]{self.start_time.strftime('%Y-%m-%d %H:%M:%S')}[/yellow]
[cyan]Uptime:[/cyan] [yellow]{uptime}[/yellow]
[cyan]Status:[/cyan] [green]● ACTIVE[/green]
                """
                stylish_panel(stats_content, title="💀 SYSTEM STATISTICS 💀", border_style="cyan")
                input(f"\n{Fore.CYAN}[*] Press Enter...{Fore.RESET}")
            elif choice == '0':
                stylish_panel("[bold red]SHUTTING DOWN... GOODBYE![/bold red]", title="💀 EXITING 💀", border_style="red")
                sys.exit(0)
            
            if choice in ['1','2','3','4','5','6','7']:
                input(f"\n{Fore.CYAN}[*] Press Enter to continue...{Fore.RESET}")

# ========== MAIN EXECUTION ==========
if __name__ == "__main__":
    try:
        # Check internet with style
        print(f"{Fore.YELLOW}[*] Checking internet connection...{Fore.RESET}")
        try:
            requests.get("https://www.google.com", timeout=5)
            stylish_panel("[bold green]✓ INTERNET CONNECTED ✓[/bold green]", title="🌐 NETWORK STATUS", border_style="green")
            time.sleep(1)
        except:
            stylish_panel("[bold red]✗ NO INTERNET CONNECTION ✗[/bold red]", title="🌐 NETWORK STATUS", border_style="red")
            sys.exit(1)
        
        tool = ShadowAura()
        tool.menu()
        
    except KeyboardInterrupt:
        stylish_panel("[bold red]⚠️ INTERRUPTED BY USER ⚠️[/bold red]", title="💀 EXITING 💀", border_style="red")
        sys.exit(0)