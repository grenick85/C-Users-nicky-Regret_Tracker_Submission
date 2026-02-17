import requests
import time

class GhostLinkInterface:
    def __init__(self):
        # Using 127.0.0.1 is more stable for local handshakes
        self.api_url = "http://127.0.0.1:8000/chat"

    def emit_signal(self, message, hr, pitch, regret_b):
        payload = {
            "message": message,
            "heart_rate": hr,
            "voice_pitch": pitch,
            "regret_score_b": regret_b  # ADDED: Matches the server's Pydantic model
        }
        try:
            resp = requests.post(self.api_url, json=payload)
            # Change 'response' to 'intervention' to match your server's return key
            print(f"[EREBUS REPLY]: {resp.json().get('intervention', 'Uplink stable.')}")
        except Exception as e:
            print(f"[ERROR]: Connection failed. {e}")

if __name__ == "__main__":
    link = GhostLinkInterface()
    # Scenario: Heart Rate spikes during a 'Voice Reflection' near a trigger
    link.emit_signal(
        message="Triggering event near the woods.", 
        hr=110, 
        pitch=42, 
        regret_b=4.5
    )