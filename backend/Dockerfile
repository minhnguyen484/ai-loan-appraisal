FROM python:3.11-slim

WORKDIR /app
COPY ./requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# create folders
RUN mkdir -p /app/uploads /app/model

COPY ./app /app/app
# copy model if exists at repo-level model/model.pkl
COPY ./model /app/model

ENV MODEL_PATH=/app/model/model.pkl
ENV UPLOAD_DIR=/app/uploads

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
