# The camera service: the one container that owns the camera; programs read its stream (port 8090).
# On a Pi 5 it uses the Pi camera (Picamera2 from the Raspberry Pi apt repo); on a laptop, CAMERA_SOURCE=synthetic.
FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl gnupg \
      python3 python3-opencv python3-numpy python3-flask python3-httpx \
 && rm -rf /var/lib/apt/lists/*
RUN set -eux; if [ "$(dpkg --print-architecture)" = "arm64" ]; then \
      curl -fsSL https://archive.raspberrypi.com/debian/raspberrypi.gpg.key | gpg --dearmor -o /usr/share/keyrings/raspberrypi.gpg; \
      echo "deb [signed-by=/usr/share/keyrings/raspberrypi.gpg] http://archive.raspberrypi.com/debian/ bookworm main" > /etc/apt/sources.list.d/raspi.list; \
      apt-get update; apt-get install -y --no-install-recommends python3-picamera2; rm -rf /var/lib/apt/lists/*; \
    fi
WORKDIR /app
COPY . /app
EXPOSE 8090
HEALTHCHECK --interval=10s --timeout=3s --start-period=20s CMD python3 -c "import urllib.request; urllib.request.urlopen('http://localhost:8090/health', timeout=2)"
CMD ["python3", "app.py"]
