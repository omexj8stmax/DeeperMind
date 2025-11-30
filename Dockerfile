FROM python:3.11-slim

# Set the working directory
WORKDIR /srv/app

# Set DEBIAN_FRONTEND to noninteractive
ENV DEBIAN_FRONTEND=noninteractive

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libsm6 \
    libxext6 \
    tesseract-ocr \
    libtesseract-dev \
    libleptonica-dev \
    libgl1-mesa-dev \
    libglib2.0-0 \
    libx11-6 \
    libxcb1 \
    libxext6 \
    libxfixes3 \
    libxi6 \
    libxrender1 \
    libxkbcommon0 \
    libxkbcommon-x11-0 \
    libegl1 \
    qt6-base-dev \
    --no-install-recommends && \
    rm -rf /var/lib/apt/lists/*

# Copy the application source code
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements_mac.txt
RUN pip install --no-cache-dir tesserocr

# Set the entrypoint
WORKDIR /srv/app/poker
