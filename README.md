# Magical AI Stream Companion

An AI co-host project for independent streamers, prioritizing gameplay performance, affordability and creator control.

**Status: early prototype.** A terminal-based companion is available. A desktop UI and OBS text-file export are also available. Optional Twitch category lookup, Windows speech and manually triggered foreground-window capture are available as experimental adapters. Direct OBS control, automatic gameplay understanding and live chat ingestion are not implemented. No adoption metrics are claimed.

## Goals

- Context-aware AI co-host for gaming and general streaming.
- Natural voice and avatar integration with OBS.
- Optional Twitch chat and stream category integration.
- Hybrid local/cloud processing with bounded token usage and minimal local resource consumption.
- Modular provider interfaces and creator-controlled privacy settings.

## Proposed architecture

Local context collector → event queue → policy and budget controller → AI provider → speech/avatar output. OBS and streaming platform adapters remain separate from the core. Screen capture and chat ingestion should be opt-in. Credentials must never be committed.

## Roadmap

1. Build and test an event-driven prototype.
2. Add configurable AI providers and token budgets.
3. Integrate OBS, Twitch and speech output.
4. Benchmark gameplay overhead and latency.
5. Publish installation instructions and a reproducible alpha release.

## Impact

The project aims to offer independent creators an accessible, extensible alternative to fragmented or resource-intensive AI streaming tools. Community feedback and contributions are welcome.

## Español

Proyecto para crear una copresentadora de IA para streamers independientes, con voz natural, integración prevista con OBS y Twitch, bajo consumo de recursos y control de costes. Las funciones descritas son objetivos, no prestaciones verificadas.

## Run the prototype

Requires Python 3.10+; no third-party dependencies.

```sh
python companion.py --provider demo --budget 2000
python -m unittest discover -s tests -v
```

The demo echoes manually entered events without calling an AI service. For actual AI responses, set `ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL` in your environment and run `python companion.py --provider anthropic`. API charges may apply. The session token budget is an estimate, not a guaranteed spending cap. Only manually entered text is sent to the provider. Never enter secrets or personal data.

## Desktop and OBS captions

Run `python desktop.py` (requires Tkinter, included with standard Windows Python installations; Linux may require python3-tk). Select demo or Anthropic, enter a stream event, and generate a response. Optionally choose a dedicated output text file. In OBS, add a Text source, enable Read from file, and select that file. Generate a response first to create it. This is file-based caption integration, not OBS WebSocket control. The desktop session uses an estimated 8,000-token budget. The UI does not capture gameplay or chat automatically.

## Experimental Windows features

Launch `start-windows.bat` after installing Python. Enable Windows speech for local text-to-speech (voice quality depends on installed voices). Capture the foreground window title with a three-second delay and review it before submitting. For Twitch category lookup set `TWITCH_CLIENT_ID` and `TWITCH_ACCESS_TOKEN` locally, enter the channel login and enable lookup. No chat ingestion is included.

## OBS avatar overlay

Choose `caption.txt` in the project directory as the desktop output file. Run `python overlay_server.py` from that directory, then add an OBS Browser Source pointing to `http://127.0.0.1:8765/`. The simple SVG avatar pulses on new captions; it is not lip-synced. The server binds only to loopback and serves only the overlay and selected caption file.

## Download and status

Use GitHub Code → Download ZIP for the source snapshot. This is an experimental source alpha, not a tested Windows installer or stable release. External APIs and Windows-specific integrations require real-environment validation. See CONTRIBUTING.md for contribution guidelines.
