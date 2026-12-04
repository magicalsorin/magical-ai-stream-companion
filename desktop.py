"""Desktop companion with explicit, manual event submission and OBS text export."""
import tkinter as tk
from tkinter import ttk, filedialog
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
from companion import Companion, anthropic_provider

def main():
    root = tk.Tk()
    root.title("Magical AI Stream Companion")
    root.geometry("640x480")
    pool = ThreadPoolExecutor(max_workers=1)
    provider = tk.StringVar(value="demo")
    category = tk.StringVar(value="Just Chatting")
    status = tk.StringVar(value="Ready — demo mode")
    target = tk.StringVar(value="")
    bot = Companion(8000)
    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)
    ttk.Label(frame, text="Provider (Claude sends entered text to its API)").pack(anchor="w")
    ttk.Combobox(frame, textvariable=provider, values=["demo", "anthropic"], state="readonly").pack(fill="x")
    ttk.Label(frame, text="Stream category").pack(anchor="w")
    ttk.Entry(frame, textvariable=category).pack(fill="x")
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
        future = pool.submit(bot.respond, value, category.get())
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
                if path:
                    dest = Path(path)
                    temp = dest.with_name(dest.name + ".tmp")
                    temp.write_text(reply, encoding="utf-8")
                    os.replace(temp, dest)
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
