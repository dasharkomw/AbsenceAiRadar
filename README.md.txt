# AbsenceAIRadar

Detects with a camera whether people are present or absent at their work post, and records each absence (who, from when, to when).

## How it works
- YOLOv8 (pretrained deep learning model) detects people in each camera frame
- Each post is a rectangle drawn at startup: green when a person is inside, red when empty
- Absences longer than 5 seconds are saved with their start and end time

## Tech stack
Python, OpenCV, Ultralytics YOLOv8, PostgreSQL

## Run it
1. `python -m pip install ultralytics opencv-python psycopg2-binary`
2. Create the `absences` table (see the SQL in the project)
3. Set `DB_PASSWORD`, then run `python monitor.py`
4. Draw a rectangle for each post, then press **q** to quit and save

## Author
Omar, engineering student. Open to PFE internship opportunities.