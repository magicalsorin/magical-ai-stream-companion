"""Desktop companion with explicit, manual event submission and OBS text export."""
import tkinter as tk
from tkinter import ttk, filedialog
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
from companion import Companion, anthropic_provider
from integrations import active_window, twitch_category, speak, write_caption

def main():
    root = tk.Tk()
    root.title("Magical AI Stream Companion")
    root.geometry("720x680")
    pool = ThreadPoolExecutor(max_workers=1)
    provider = tk.StringVar(value="demo")
    category = tk.StringVar(value="Just Chatting")
    status = tk.StringVar(value="Ready — demo mode")
    target = tk.StringVar(value="")
    voice = tk.BooleanVar(value=False)
    login = tk.StringVar(value="")
    use_twitch = tk.BooleanVar(value=False)
    window_context = tk.StringVar(value="")
    bot = Companion(8000)
    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)
    ttk.Label(frame, text="Provider (Claude sends entered text to its API)").pack(anchor="w")
    ttk.Combobox(frame, textvariable=provider, values=["demo", "anthropic"], state="readonly").pack(fill="x")
    ttk.Label(frame, text="Stream category").pack(anchor="w")
    ttk.Entry(frame, textvariable=category).pack(fill="x")
    ttk.Checkbutton(frame, text="Read Twitch live category (optional)", variable=use_twitch).pack(anchor="w")
    ttk.Entry(frame, textvariable=login).pack(fill="x")
    ttk.Checkbutton(frame, text="Speak response using Windows voice", variable=voice).pack(anchor="w")
    def capture():
        status.set("Switch to your game within 3 seconds")
        def read():
            window_context.set(active_window())
            status.set("Window title captured; review before sending")
        root.after(3000, read)
    ttk.Button(frame, text="Capture active window title in 3 seconds", command=capture).pack(anchor="w")
    ttk.Entry(frame, textvariable=window_context).pack(fill="x")
    ttk.Label(frame, text="Describe a stream event (do not enter secrets)").pack(anchor="w")
    event = tk.Text(frame, height=4)
    event.pack(fill="x")
    output = tk.Text(frame, height=7, state="disabled")
    def choose():
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text", "*.txt")])
        if path:
            target.set(path)
    ttk.Button(frame, text="Choose OBS text output file", command=choose).pack(anchor="w")
    ttk.Label(frame, textvariable=target, wraplength=580).pack(anchor="w")
    def submit():
        value = event.get("1.0", "end").strip()
        if not value:
            return
        bot.provider = anthropic_provider if provider.get() == "anthropic" else bot.demo
        path = target.get()
        send.configure(state="disabled")
        status.set("Working...")
        cat, channel, lookup, spoken, window = category.get(), login.get(), use_twitch.get(), voice.get(), window_context.get()
        def work():
            actual = twitch_category(channel) if lookup and channel else cat
            context = value + ("\nWindow title: " + window if window else "")
            reply = bot.respond(context, actual)
            if path:
                write_caption(path, reply)
            if spoken:
                speak(reply)
            return reply
        future = pool.submit(work)
        def poll():
            if not future.done():
                root.after(100, poll)
                return
            try:
                reply = future.result()
                output.configure(state="normal")
                output.delete("1.0", "end")
                output.insert("1.0", reply)
                output.configure(state="disabled")
                status.set(f"Remaining estimated tokens: {bot.remaining}")
            except Exception as exc:
                status.set(f"Failed: {type(exc).__name__}")
            finally:
                send.configure(state="normal")
        root.after(100, poll)
    send = ttk.Button(frame, text="Generate response", command=submit)
    send.pack(anchor="w", pady=8)
    output.pack(fill="both", expand=True)
    ttk.Label(frame, textvariable=status).pack(anchor="w")
    def close():
        pool.shutdown(wait=False, cancel_futures=True)
        root.destroy()
    root.protocol("WM_DELETE_WINDOW", close)
    root.mainloop()

if __name__ == "__main__":
    main()
