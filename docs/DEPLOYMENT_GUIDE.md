# VISION AI Deployment Guide

From Windows PowerShell:

```powershell
cd "E:\VISION AI\alpr"
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -e ".[onnx,dashboard]"
.venv\Scripts\python.exe -m vision_ai models download
.venv\Scripts\python.exe -m vision_ai user add admin --role admin
.\start.ps1
```

Stop with `Ctrl+C`. The BAT alternative is `start.bat`. Data remains in `data/`.
