import json
import time
import sys
from pathlib import Path
from pypresence import Presence

CONFIG_PATH = Path(__file__).parent / "config.json"

def load_config():
    with open(CONFIG_PATH) as f:
        cfg = json.load(f)
    if cfg.get("client_id") in ("", "REPLACE_WITH_YOUR_DISCORD_APP_ID", None):
        print("Set client_id in config.json from https://discord.com/developers/applications")
        sys.exit(1)
    return cfg

def main():
    cfg = load_config()
    rpc = Presence(str(cfg["client_id"]))
    rpc.connect()

    # Backdate the start so the timer shows 56:28 by default (see elapsed_offset_seconds).
    start = int(time.time()) - int(cfg.get("elapsed_offset_seconds", 3388))

    print(f"Connected. Showing {cfg['server']} | Real {cfg['real_ip']} | Mullvad {cfg['mullvad_ip']}")
    print("Edit config.json to change IPs/server. Ctrl+C to stop.")

    rpc.update(
        details=f"Connected to {cfg['server']}",
        start=start,
        large_image="mullvad",
        large_text="Mullvad VPN",
        buttons=[
            {"label": f"Real IP: {cfg['real_ip']}"[:32], "url": cfg.get("real_ip_url", "https://mullvad.net/en/check")},
            {"label": f"Mullvad IP: {cfg['mullvad_ip']}"[:32], "url": cfg.get("mullvad_ip_url", "https://mullvad.net/en/check")},
        ],
    )

    try:
        while True:
            time.sleep(15)
    except KeyboardInterrupt:
        rpc.close()

if __name__ == "__main__":
    main()
