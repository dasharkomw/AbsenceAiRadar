# AbsenceAiRadar

Detects with a camera whether each person is **present** or **absent** at their workstation, using **YOLOv8** and **OpenCV**. Absences are logged to a CSV file.

## How it works

1. At startup, you draw a box around each workstation (one per person).
2. On every frame, YOLOv8 detects the people in the image.
3. If a person's center point is inside a workstation box, that post is **PRESENT** (green). Otherwise it's **ABSENT** (red), with the time the absence started.
4. When someone comes back, the absence is saved to `absences.csv` (absences shorter than 5 seconds are ignored).

## Requirements

- Python 3.9+
- A webcam (or a phone camera stream)

```bash
pip install -r requirements.txt
```

The YOLOv8 model (`yolov8n.pt`) downloads automatically on the first run.

## Usage

```bash
python monitor.py
```

1. Draw a box for each post, then press **Enter** to confirm each one.
2. Watch the live view.
3. Click the window and press **q** to quit. Absences still running are saved too.

## Output

`absences.csv`:

| name | absent_from | absent_to | seconds |
|------|-------------|-----------|---------|
| Ali  | 2026-12-15 21:10:05 | 2026-12-15 21:12:30 | 145 |

## Configuration

In `monitor.py`:

- `["Ali", "Sara", "Omar"]`: the names of the posts
- `MIN_SECONDS`: the shortest absence that gets logged
- `cv2.VideoCapture(0)`: the camera (0 = default webcam, or a stream URL)

## Limitations

- It checks whether *a* person is at a post, not *who* the person is.
- The camera must stay fixed, because the boxes are drawn once at the start.

## Planned improvements

- Store absences in a PostgreSQL database, with an `employees` table and an `absences` table
- Spring Boot REST API (read-only) to get each employee's absences per day
- Angular dashboard to view daily absences per employee

## Note

Only use this with the consent of the people being filmed.