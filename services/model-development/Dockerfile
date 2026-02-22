FROM python:3.11-slim

WORKDIR /app

# Install dependencies
<<<<<<< HEAD
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY app/ /app
COPY config/ /app/config
COPY data/ /app/data

# Create model output directory
RUN mkdir -p /models

# Run training script
CMD ["python", "train.py"]
=======
COPY services/model-development/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY services/model-development/app ./app
COPY services/model-development/config ./config
COPY services/model-development/data ./data

# Create model directory (this will be mounted by K8s PVC)
RUN mkdir -p /models

ENV PYTHONPATH=/app

CMD ["python", "app/train.py"]
>>>>>>> upstream/jx_test
