# VISION AI Technical Decisions

- SQLite/WAL: local, transaction-safe and sufficient for one gate PC.
- ONNX Runtime: CPU-compatible local inference.
- YOLOX vehicle model and YOLO-v9 plate model: local models with documented licences.
- Fast Plate OCR: cct-s is the current OCR default.
- Unverified readings stay pending or rejected; never become trusted registrations automatically.
- Excel uses `openpyxl`; files are generated in temporary files and atomically replaced.
