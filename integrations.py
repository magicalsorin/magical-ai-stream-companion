"""Optional streaming adapters. No automatic network calls on import."""
import os
import sys
import subprocess
import ctypes
import json
import urllib.request
import urllib.parse
from pathlib import Path

def active_window():
    """Return foreground window title on Windows; no screen capture."""
    if sys.platform != "win32":
        return ""
    user32 = ctypes.windll.user32
    hwnd = user32.GetForegroundWindow()
    buf = ctypes.create_unicode_buffer(1024)
    user32.GetWindowTextW(hwnd, buf, len(buf))
    return buf.value

def twitch_category(login):
    """Read public stream metadata via Twitch Helix with user-supplied credentials."""
    client = os.environ.get("TWITCH_CLIENT_ID")
    token = os.environ.get("TWITCH_ACCESS_TOKEN")
    if not client or not token:
        raise ValueError("Set TWITCH_CLIENT_ID and TWITCH_ACCESS_TOKEN")
    url = "https://api.twitch.tv/helix/streams?" + urllib.parse.urlencode({"user_login": login})
    req = urllib.request.Request(url, headers={"Client-ID": client, "Authorization": "Bearer " + token})
    with urllib.request.urlopen(req, timeout=10) as response:
        rows = json.load(response)["data"]
    return rows[0]["game_name"] if rows else "Offline"

def speak(text):
    """Use the local Windows speech engine."""
    if sys.platform != "win32":
        raise RuntimeError("Voice playback currently supports Windows only")
    # Local Windows speech engine; no cloud request or shell interpolation.
    script = "Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Speak([Console]::In.ReadToEnd())"
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
                   input=text, text=True, check=True, timeout=60)

def write_caption(path, text):
    dest = Path(path)
    temp = dest.with_name(dest.name + ".tmp")
    temp.write_text(text, encoding="utf-8")
    os.replace(temp, dest)
