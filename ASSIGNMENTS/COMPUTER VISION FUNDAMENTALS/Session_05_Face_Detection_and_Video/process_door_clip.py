from pathlib import Path
import cv2, csv

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
source = ASSETS / "door_clip.mp4"
if not source.exists():
    source = ASSETS / "door_clip_demo.mp4"
    print("NOTICE: using synthetic demonstration video. Replace with your own door_clip.mp4 for submission.")

cap = cv2.VideoCapture(str(source))
if not cap.isOpened():
    raise RuntimeError(f"Cannot open video: {source}")
fps = cap.get(cv2.CAP_PROP_FPS) or 15.0
input_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
writer = None
rows, previous, frame_no = [], None, 0
try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, (480, int(frame.shape[0] * 480 / frame.shape[1])))
        blurred = cv2.GaussianBlur(frame, (5, 5), 0)
        gray = cv2.cvtColor(blurred, cv2.COLOR_BGR2GRAY)
        motion_pixels = 0
        if previous is not None:
            difference = cv2.absdiff(gray, previous)
            _, mask = cv2.threshold(difference, 25, 255, cv2.THRESH_BINARY)
            motion_pixels = cv2.countNonZero(mask)
        total = gray.size
        motion = previous is not None and motion_pixels > 0.02 * total
        faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40))
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, f"Frame {frame_no}", (12, 28), cv2.FONT_HERSHEY_SIMPLEX, .7, (255,255,255), 2)
        if motion:
            cv2.putText(frame, "MOTION", (12, 58), cv2.FONT_HERSHEY_SIMPLEX, .8, (0,0,255), 2)
        if writer is None:
            height, width = frame.shape[:2]
            writer = cv2.VideoWriter(str(OUT/"door_clip_annotated.mp4"), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width,height))
            if not writer.isOpened():
                raise RuntimeError("Could not create annotated MP4 output.")
        writer.write(frame)
        rows.append({"frame_no": frame_no, "motion_pixels": motion_pixels, "motion_flag": bool(motion)})
        previous = gray
        frame_no += 1
finally:
    cap.release()
    if writer is not None:
        writer.release()

with (OUT/"motion_log.csv").open("w", newline="", encoding="utf-8") as f:
    writer_csv = csv.DictWriter(f, fieldnames=["frame_no","motion_pixels","motion_flag"])
    writer_csv.writeheader()
    writer_csv.writerows(rows)
if frame_no != input_count:
    raise AssertionError(f"Frame count mismatch: input={input_count}, output={frame_no}")
print(f"Processed {frame_no} frames; input/output frame counts match.")
print("Saved:", OUT/"motion_log.csv", "and", OUT/"door_clip_annotated.mp4")
