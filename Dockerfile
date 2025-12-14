FROM python:3.11-slim

WORKDIR /app

RUN mkdir -p /data

ENV FLASK_SECRET_KEY="my_super_fixed_secret_key_999999"
ENV PYTHONUNBUFFERED=1

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 3000

CMD ["python", "app.py"]