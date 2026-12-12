# VISION AI Deployment Guide

From Windows PowerShell:

```powershell
cd "E:\VISION AI\alpr"
.\setup.bat
.venv\Scripts\python.exe -m vision_ai user add admin --role admin
.\start.bat
```

The bootstrap requires Python 3.12 and internet access once to install packages and download models.
After setup, models and inference are local. Stop with `Ctrl+C` or run `stop.bat` from another
terminal. Data remains in `data/` and is not included in the repository.
