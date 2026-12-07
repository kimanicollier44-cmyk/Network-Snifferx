FROM python:3.12-slim
WORKDIR /app
COPY main.py data.py engine.py features.py council.py channels.py gates.py gemini_door.py internet_door.py google_flow.py honeypotx.py sandbox_api.py wifi_beacon.py wifi_handshake.py wifi_rogue.py wifi_triangulation.py wifi_hardening.py wifi_rf.py ./
COPY tests ./tests
CMD ["python", "main.py", "check"]
