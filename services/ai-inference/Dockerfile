FROM python:3.11-slim

WORKDIR /app

COPY services/ai-inference/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY services/ai-inference/app ./app
COPY services/model-development/models/best_model.joblib /models/best_model.joblib

ENV PYTHONPATH=/app
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
