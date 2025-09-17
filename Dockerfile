FROM python:3.11-slim

RUN pip install flask

WORKDIR /app
COPY app.py /app/app.py

EXPOSE 5000
CMD ["python", "app.py"]
