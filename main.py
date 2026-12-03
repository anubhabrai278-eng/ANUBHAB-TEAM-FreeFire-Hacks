import os
import sys
import time
import random
import string
import shutil
import subprocess
import platform
from termcolor import colored

CHANNEL_URL = "https://youtube.com/@hackers_colony_tech?si=4ShUWvlCJUNi749h"


def open_url(url):
    """
    Tries several ways to open a URL, because a single method
    (webbrowser.open) often fails silently on phones (Termux),
    headless servers, or restricted shells.
    Returns True if any method ran without raising an error.
    """
    system = platform.system().lower()
    is_termux = "com.termux" in os.environ.get("PREFIX", "")

    attempts = []

    if is_termux:
        attempts.append(["termux-open-url", url])
    elif system == "linux":
        attempts.append(["xdg-open", url])
    elif system == "darwin":
        attempts.append(["open", url])
    elif system == "windows":
        attempts.append(["cmd", "/c", "start", "", url])

    for cmd in attempts:
        try:
            subprocess.run(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
            return True
        except FileNotFoundError:
            continue
        except Exception:
            continue

    # Fallback: plain webbrowser module
    try:
        import webbrowser
        return webbrowser.open(url, new=2)
    except Exception as e:
        print(colored(f"[!] Could not auto-open browser: {e}", "red"))
        return False


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def type_print(text, color="cyan", delay=0.01):
    for char in text:
        print(colored(char, color), end="", flush=True)
        time.sleep(delay)
    print()


def loading_bar(text, color="green", duration=1.5):
    print(colored(f"\n[ SYSTEM ] {text}", color))
    steps = 30
    for i in range(steps + 1):
        pct = int(i / steps * 100)
        bar = "█" * i + "░" * (steps - i)
        sys.stdout.write("\r" + colored(f"  [{bar}] {pct:3d}%", color))
        sys.stdout.flush()
        time.sleep(duration / steps)
    print()


def spinner(text, color="cyan", duration=1.5):
    frames = ["|", "/", "-", "\\"]
    end = time.time() + duration
    i = 0
    while time.time() < end:
        sys.stdout.write("\r" + colored(f"[{frames[i % 4]}] {text}", color))
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    print(colored(f"\r[+] {text} COMPLETE        ", "green"))


def matrix_rain(duration=2.5):
    width = shutil.get_terminal_size((80, 24)).columns
    chars = string.ascii_letters + string.digits + "@#$%&*+=<>"
    drops = [0] * width
    end = time.time() + duration
    while time.time() < end:
        line = ""
        for i in range(width):
            if random.random() < 0.04:
                drops[i] = random.randint(4, 10)
            if drops[i] > 0:
                line += colored(random.choice(chars), "green")
                drops[i] -= 1
            else:
                line += " "
        print(line)
        time.sleep(0.04)


def glitch_text(text, color="red", rounds=8):
    noise = "!@#$%^&*()_+{}|:<>?/\\░▒▓"
    for r in range(rounds + 1):
        out = ""
        for ch in text:
            if ch == " " or random.random() < r / rounds:
                out += ch
            else:
                out += random.choice(noise)
        sys.stdout.write("\r" + colored(out, color, attrs=["bold"]))
        sys.stdout.flush()
        time.sleep(0.06)
    print()


def boot_log():
    modules = [
        "kernel.core", "net.interface", "ui.renderer",
        "demo.sandbox", "anubhab.modules",
    ]
    for m in modules:
        t = time.strftime("%H:%M:%S")
        addr = "0x" + "".join(random.choices("0123456789ABCDEF", k=8))
        print(colored(f"[{t}] ", "cyan") + colored(f"loading {m:<16} @ {addr} ", "white") + colored("[OK]", "green"))
        time.sleep(random.uniform(0.08, 0.25))


_intro_done = False  # guard so intro() can never run twice in one session


def intro():
    global _intro_done
    if _intro_done:
        return
    _intro_done = True

    if os.name != "nt":
        os.system("pkill php >/dev/null 2>&1")  # kills any running PHP servers

    clear()
    matrix_rain(2)
    clear()

    print(colored(r"""
               _____ _____    _    __  __
              |_   _| ____|  / \  |  \/  |
                | | |  _|   / _ \ | |\/| |
                | | | |___ / ___ \| |  | |
                |_| |_____/_/   \_\_|  |_|
    """, "red", attrs=["bold"]))

    boot_log()
    loading_bar("Initializing terminal core", "green", 1.5)
    spinner("Verifying subscriber status", "cyan", 1.5)

    print(colored("\nSubscribe Our Channel to use this tool For Free!", "yellow", attrs=["bold"]))
    glitch_text("Redirecting to our YouTube channel...", "magenta")

    spinner("Opening YouTube channel", "magenta", 1.5)
    opened = open_url(CHANNEL_URL)
    if opened:
        print(colored("[+] YouTube channel opened successfully", "green"))
    print(colored(f"[+] Link: {CHANNEL_URL}", "yellow"))
    time.sleep(2)

    clear()

    logoo = r"""
    █████╗  ███╗   ██╗██╗   ██╗██████╗ ██╗  ██╗ █████╗ ██████╗
    ██╔══██╗████╗  ██║██║   ██║██╔══██╗██║  ██║██╔══██╗██╔══██╗
    ███████║██╔██╗ ██║██║   ██║██████╔╝███████║███████║██████╔╝
    ██╔══██║██║╚██╗██║╚██╗ ██╔╝██╔══██╗██╔══██║██╔══██║██╔══██╗
    ██║  ██║██║ ╚████║ ╚████╔╝ ██████╔╝██║  ██║██║  ██║██████╔╝
    ╚═╝  ╚═╝╚═╝  ╚═══╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝

        ████████╗███████╗ █████╗ ███╗   ███╗
        ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║
           ██║   █████╗  ███████║██╔████╔██║
           ██║   ██╔══╝  ██╔══██║██║╚██╔╝██║
           ██║   ███████╗██║  ██║██║ ╚═╝ ██║
           ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝
    """

    for i, line in enumerate(logoo.splitlines()):
        color = "red" if i % 1 == 0 else "yellow"
        type_print(line, color, 0.0015)

    type_print("               __ANUBHAB free fire Hacking Tool__", "yellow")
    print(colored("         >> By ANUBHAB TEAM | ANUBHAB TEAM Official <<", "cyan"))

    loading_bar("Loading demo modules", "green", 1.5)
    loading_bar("Rendering terminal components", "cyan", 1.5)
    spinner("Finalizing environment", "cyan", 1.5)

    print(colored("""
    ╔══════════════════════════════════════════════╗
    ║               SYSTEM INFORMATION             ║
    ╠══════════════════════════════════════════════╣
    ║  TEAM       : ANUBHAB TEAM                   ║
    ║  STATUS     : ONLINE                         ║
    ║  MODE       : FREE FIRE ID HACK                        ║
    ╚══════════════════════════════════════════════╝
    """, "green"))

    print(colored("\n     Tool to Hack free fire via Cloudflare Tunnel\n", "green"))


def show_menu():
    print(colored("""
    ╔══════════════════════════════════════╗
    ║          ANUBHAB TEAM MENU           ║
    ╠══════════════════════════════════════╣
    ║       [1] Start Free fire             ║
    ║       [2] Exit                       ║
    ╚══════════════════════════════════════╝
    """, "green"))


if __name__ == "__main__":
    try:
        intro()
        show_menu()
    except KeyboardInterrupt:
        print(colored("\n[!] Exited.", "red"))

def start_server():
    port = input(colored("\nEnter port (default 8080): ","green")).strip()
    if not port:
        port = "8080"
    print(colored(f"\n[+] Starting local PHP server on http://0.0.0.0:{port} ...", "green"))
    time.sleep(1)
    os.system(f"php -S 0.0.0.0:{port} &")
    time.sleep(2)
    print(colored("\n[!] Now open another terminal and run this command:", "cyan"))
    print(colored(f"cloudflared tunnel --url http://localhost:{port}", "magenta"))
    
    
    print(colored("\nYour Hacked data will be saved in data.log\n","yellow"))

def main():
    intro()
    while True:
        show_menu()
        choice = input(colored("\nEnter your choice [1-2]: ", "blue"))
        if choice == "1":
            start_server()
            break
        elif choice == "2":
            print(colored("\nExiting... Bye Hacker!", "red"))
            time.sleep(1)
            break
        else:
            print(colored("Invalid input. Try again.\n", "red"))

if __name__ == "__main__":
    main()
