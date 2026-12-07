import os

ENTRY = """FORMULA: LOCK CHARACTER, SOUND, LOOK.

CHARACTER: Milo = small orange tabby, big green eyes, blue knitted scarf, pink nose. Keep one sheet + front/side refs. Reuse it verbatim in every prompt; seed 42.

TEMPLATE: [Milo lock] + [action] + [light/mood] + [camera]. Style, always: Pixar-style 3D, 9:16, 24fps, soft warm light, no text.

WORKFLOW: 1) Sheet + refs. 2) Write 3 scene prompts. 3) Stills: Midjourney, seed 42, --ar 9:16. 4) Animate: Pika, motion 3/10, slow push-in. 5) Upscale 1080x1920, Topaz. 6) Edit in CapCut; check Milo frame by frame.

SOUND: Milo's meow = ElevenLabs voice Milo-01, same ID always. Rain loop -18dB. One piano track, 60bpm, duck -6dB under meow.

SCENES: 1) Milo walks alone in rain, lantern unlit, grey-blue light. 2) Lantern glows warm gold, rain turns to sparkles, close on his eyes. 3) Milo shares the light with friends under one big umbrella.

CARRY: Paste seed, refs, voice ID, style line into each scene; match N's last frame to N+1's first before rendering."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
