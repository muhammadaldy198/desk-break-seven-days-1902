from pathlib import Path
# A short daily reset that fits between ordinary desk tasks.

TEXT = """7-Day Desk Breaks (no equipment; gentle; stop if pain/dizzy):
Day 1 10:00 4m: Stretch seated chest opener 30sx2; Eye rest far gaze 20sx2; Posture feet flat, sit tall 60s; Breathing in4/out6x8.
Day 2 11:00 4m: Stretch shoulder rolls 30s/way; Eye rest far gaze 20sx2; Posture chin level 60s; Breathing in4/out4x10.
Day 3 10:30 4m: Stretch seated side reach 30s/side; Eye rest far gaze 20sx2; Posture shoulder blades together 10sx6; Breathing in3/out5x10.
Day 4 14:00 4m: Stretch forearm palm up/down 15sx4; Eye rest far gaze 20sx2; Posture hips back, feet flat 60s; Breathing in5/out5x8.
Day 5 15:00 4m: Stretch calf at desk, heel down 30s/leg; Eye rest far gaze 20sx2; Posture stand tall 60s; Breathing in4/out6x8.
Day 6 11:30 4m: Stretch hip-flexor step-back, hold desk 30s/side; Eye rest far gaze 20sx2; Posture ribs over hips 60s; Breathing in3/out5x10.
Day 7 14:30 4m: Stretch upper-back hug 30sx2; Eye rest far gaze 20sx2; Posture stand tall, shoulders low 60s; Breathing in4/out4x10.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
