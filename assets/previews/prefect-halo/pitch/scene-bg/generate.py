#!/usr/bin/env python3
"""Generate cinematic 'actor in scene' background images via Gemini 2.5 Flash Image."""
import os, sys, json, base64, urllib.request, urllib.error, time, ssl, certifi
from pathlib import Path

SSL_CTX = ssl.create_default_context(cafile=certifi.where())

# Load API key from .env (one dir up)
env_path = Path(__file__).parent.parent / '.env'
api_key = None
if env_path.exists():
    for line in env_path.read_text().splitlines():
        if line.startswith('GEMINI_API_KEY='):
            api_key = line.split('=', 1)[1].strip()
api_key = api_key or os.environ.get('GEMINI_API_KEY')
if not api_key:
    sys.exit('GEMINI_API_KEY not set')

URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent?key={api_key}"

# Cinematic scene prompts — each shot establishes the character in their world
# Shared style suffix locks the look
STYLE = ("Shot on Arri Alexa, anamorphic 2.39:1, shallow depth of field, ultra-detailed, "
         "premium psychological thriller, obsidian and gold palette, dramatic side lighting, "
         "atmospheric haze, film grain, anamorphic lens flare, no text, no watermark, "
         "wide aspect ratio cinematic still")

SCENES = {
    "jade": (
        "A confident Black woman CEO in a floor-length gold sequin gown stands alone at the "
        "window of her obsidian Atlanta penthouse at night. Floor-to-ceiling glass, Atlanta skyline "
        "bokeh behind her, golden city lights. Her reflection ghosts in the glass. She is mid-thirties, "
        "powerful, watchful. Mood: ambitious, isolated, dangerous. " + STYLE
    ),
    "jamal": (
        "A Black billionaire tech founder in a tailored midnight suit stands inside a vast neon-lit "
        "server room — a 'cyber room' with glowing data walls displaying biometric streams and faces. "
        "Cold blue and gold accent lighting, his face half in shadow. He is in his late thirties, "
        "obsessive, brilliant, calm. Mood: surveillance, control, omniscience. " + STYLE
    ),
    "marcus": (
        "A distinguished Black senator in his fifties sits in the back of a luxury sedan at night, "
        "city lights streaking past the rain-streaked windows. He is on the phone, expression drawn. "
        "Government license plate. Wet asphalt, headlights flaring. Mood: doomed, political, "
        "unaware of the danger watching him. " + STYLE
    ),
    "shawn": (
        "A handsome Black man in his thirties stands inside a glass elevator of a luxury Atlanta "
        "hotel at night, city visible through the shaft, golden hour just past. He is checking his "
        "phone, smiling at a photo. Architectural concrete and brass. Mood: warm, hopeful, "
        "tragically about to fall. " + STYLE
    ),
    "trent": (
        "A young Black bodyguard in a fitted black suit stands alert in the marble lobby of an "
        "Atlanta luxury hotel at night. Earpiece, watchful eyes, broad shoulders. Background: "
        "obsidian floors and gold pillars, soft yellow chandelier glow. Mood: protective, coiled, "
        "loyal. " + STYLE
    ),
    "brandy": (
        "A polished Black woman in her thirties — sharp marketing executive — stands in a glass-walled "
        "conference room overlooking Atlanta at golden hour. Tailored cream blazer, gold jewelry, "
        "tablet in hand. Mood: ambitious, calculating, second-in-command. " + STYLE
    ),
    "kelly": (
        "A stylish Black woman in her late twenties — trusted best friend — sits at a candlelit "
        "rooftop bar in Atlanta, twilight skyline behind her. Champagne flute, knowing smile, "
        "warm earth-tone silk blouse. Mood: confidante, observant, the one who knows. " + STYLE
    ),
    "mama": (
        "A regal older Black woman — the matriarch — sits in a warmly lit traditional dining room "
        "of a Southern home, hands folded over a worn family Bible. Soft amber lamps, lace tablecloth, "
        "framed family photos behind her. Mood: rooted, prophetic, protective grandmother. " + STYLE
    ),
}

def generate(name: str, prompt: str, out: Path) -> bool:
    body = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE", "TEXT"]}
    }).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180, context=SSL_CTX) as r:
            data = json.loads(r.read())
    except urllib.error.HTTPError as e:
        print(f"  ✗ {name}: HTTP {e.code} {e.read().decode()[:200]}")
        return False
    except Exception as e:
        print(f"  ✗ {name}: {e}")
        return False

    if 'candidates' not in data:
        print(f"  ✗ {name}: {json.dumps(data)[:200]}")
        return False
    for part in data['candidates'][0]['content']['parts']:
        if 'inlineData' in part:
            out.write_bytes(base64.b64decode(part['inlineData']['data']))
            print(f"  ✓ {name} → {out.name} ({out.stat().st_size//1024} KB)")
            return True
    print(f"  ✗ {name}: no image in response")
    return False

def main():
    out_dir = Path(__file__).parent
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(SCENES.keys())
    for name in targets:
        if name not in SCENES:
            print(f"  ? skipping unknown: {name}")
            continue
        out = out_dir / f"{name}.png"
        if out.exists() and out.stat().st_size > 100_000:
            print(f"  · {name}: already exists, skipping")
            continue
        print(f"  → generating {name}...")
        generate(name, SCENES[name], out)
        time.sleep(1)

if __name__ == '__main__':
    main()
