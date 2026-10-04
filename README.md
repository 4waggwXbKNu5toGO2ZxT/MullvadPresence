# MullvadPresence

A small novelty script that shows a fake "Playing Mullvad VPN" status in Discord Rich Presence, with a connection timer and two buttons labelled with IPs.

The IPs are set manually in `config.json`. Nothing is detected, and nothing real is exposed; the script only paints a status label. This is a desktop toy, not a VPN status feed.

The defaults use documentation-only addresses (`192.0.2.1`, `198.51.100.2` from RFC 5737) so a real IP is never shown by accident.

## Setup

1. Install the dependency:
   ```
   pip install -r requirements.txt
   ```
2. Create an application at https://discord.com/developers/applications
3. Copy its Application ID into `config.json` as `client_id`.
4. Under Rich Presence > Art Assets, upload an image named `mullvad` (512x512 PNG).
5. Keep the Discord desktop client running.

## Run

```
python main.py
```

Edit `config.json` to change what is displayed:

```json
{
  "client_id": "REPLACE_WITH_YOUR_DISCORD_APP_ID",
  "server": "se-sto-wg-101",
  "real_ip": "192.0.2.1",
  "mullvad_ip": "198.51.100.2",
  "real_ip_url": "https://mullvad.net/en/check",
  "mullvad_ip_url": "https://mullvad.net/en/check",
  "elapsed_offset_seconds": 3388
}
```

- `server`: text shown after "Connected to".
- `real_ip` and `mullvad_ip`: the two button labels.
- `elapsed_offset_seconds`: how far back the timer starts. `3388` shows 56:28, and `0` starts from zero.

Restart the script after editing.

## Vencord alternative (no Python)

With Vencord you can set the same status directly from Settings > Vencord > Custom Rich Presence:

```json
{
  "name": "Mullvad VPN",
  "details": "Connected to ca-tor-wg-001",
  "state": "Connected",
  "applicationId": "YOUR_APP_ID",
  "assets": { "large_image": "mullvad", "large_text": "Mullvad VPN" },
  "timestamps": { "fromType": "elapsed", "elapsedOffset": 3388 },
  "buttons": [
    { "label": "Real IP: 192.0.2.1", "url": "https://mullvad.net/en/check" },
    { "label": "Mullvad IP: 198.51.100.2", "url": "https://mullvad.net/en/check" }
  ],
  "type": 1
}
```

## Notes

- Discord caps button labels at 32 characters, so the script truncates them.
- The IPs in the buttons are plain text. They are not validated or looked up.
- This is a joke project and is not affiliated with Mullvad VPN.

