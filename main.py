import os

SENTENCE = "Give every daily check-in a one-tap \"mint a streak badge\" button that turns a 7-day streak into a tradable badge, so check-ins create mints and mints advertise check-ins."

def main():
    text = SENTENCE.strip()
    if not text or len(text) > 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
