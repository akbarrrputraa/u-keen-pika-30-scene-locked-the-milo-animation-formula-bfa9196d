import os

ENTRY = """LOCK (verbatim/scene; vary [SCENE]): Milo, chubby orange tabby, cream muzzle/chest/paws, 3 forehead stripes, amber eyes, torn left-ear tip, teal collar+brass bell; soft 3D storybook, no text.
SOUND: rain -18dB+lantern hum 196Hz -24dB ALL scenes; felt-piano 4-note motif 72bpm; chirp-meow, bell steps.
TEMPLATE: [LOCK]+[SCENE]+[camera]+blue-grey rain vs amber glow, wet reflections; neg: morphing, extra limbs, daylight.
FLOW: 1 Flux/Midjourney sheet front/side/3-4 --cref --cw100 seed4217, 6 keyframes 16:9. 2 Kling/Runway img2vid 5s 24fps 1080p motion4 seed4217; last frame=next first. 3 Topaz x2, DaVinci teal/amber LUT grain12%. 4 Rain+hum bed first, piano/SFX after, -14LUFS. Drift=reject, regen seed; QC first/last frames.
SCENES: 1 WS rainy cobbles, awning, dark lantern opposite, push-in. 2 MS puddle dash, track L>R. 3 CU paw touches lantern, hum swells. 4 Ignition, amber face, orbit30. 5 Low track, carries lantern, glow trail. 6 WS rain eases, motif resolves, hold2s fade."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
