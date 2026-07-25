# Solar Vision AI — Deployment Guide

## Local Development (Windows)

### Prerequisites
- Python 3.13 standard build (`python.exe`) — **NOT** the free-threaded build (`python3.13t.exe`)
- Use `py -3.13` to invoke the correct interpreter

### First-Time Setup
```powershell
# 1. Navigate to the Code folder
cd "c:\Indie_projects\Solar_Vision_AI\Code"

# 2. Install dependencies using the standard Python 3.13 build
py -3.13 -m pip install -r requirements.txt

# 3. Run the app
py -3.13 -m streamlit run app.py
```

The app will open at **http://localhost:8501**

---

## Linux / Ubuntu Server

```bash
sudo apt update && sudo apt install python3-pip -y

cd /path/to/Solar_Vision_AI/Code
pip3 install -r requirements.txt

# Temporary (foreground)
python3 -m streamlit run app.py

# Permanent (background, survives SSH disconnect)
nohup python3 -m streamlit run app.py --server.port 8501 &
```

---

## Streamlit Community Cloud (Free Hosting)

1. Push the `Code/` folder contents + `trained_effnet_finetune.h5` to a GitHub repo
2. Go to https://share.streamlit.io → "New app"
3. Set:
   - **Repository**: your GitHub repo
   - **Branch**: `main`
   - **Main file path**: `app.py`
4. Click **Deploy** — free, auto-restarts on push

---

## Docker

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["python", "-m", "streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

```bash
docker build -t solar-vision-ai .
docker run -p 8501:8501 solar-vision-ai
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: tensorflow` | Run `py -3.13 -m pip install tensorflow` |
| `FileNotFoundError: trained_effnet_finetune.h5` | Ensure the `.h5` file is in the same `Code/` folder as `app.py` |
| `use_column_width deprecated` | Fixed — now uses `use_container_width` |
| TF not found on Python 3.13t | Use `py -3.13` (standard build), not `py` (free-threading build) |
