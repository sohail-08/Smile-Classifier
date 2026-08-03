FROM python:3.12-slim

# ----------------------------
# Environment variables
# ----------------------------

ENV PYTHONUNBUFFERED=1
ENV TZ=Asia/Dhaka

# ----------------------------
# Working directory
# ----------------------------

WORKDIR /app

# ----------------------------
# Install system packages
# ----------------------------

RUN apt-get update && apt-get install -y \
    tzdata \
    libgl1 \
    libglib2.0-0 \
    && ln -snf /usr/share/zoneinfo/$TZ /etc/localtime \
    && echo $TZ > /etc/timezone \
    && rm -rf /var/lib/apt/lists/*

# ----------------------------
# Install Python packages
# ----------------------------

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# ----------------------------
# Copy project
# ----------------------------

COPY . .

# ----------------------------
# Expose FastAPI port
# ----------------------------

EXPOSE 8000

# ----------------------------
# Start FastAPI
# ----------------------------

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]