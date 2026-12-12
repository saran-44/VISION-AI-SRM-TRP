# VISION AI Architecture

Camera workers decode local/private-network sources. Each worker runs vehicle detection, tracking,
plate detection, OCR voting, direction judgement, recognition, evidence capture and SQLite insertion.
The FastAPI server provides authenticated dashboard, live MJPEG, SSE, review, history and exports.
Evidence files are filesystem artifacts referenced by event rows. SQLite WAL is the source of truth.
Retention, replay and reporting operate from the same database/event model.
