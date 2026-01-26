FROM python:3.13-slim

WORKDIR /app

COPY app.py .
COPY templates/ templates/

RUN pip install flask flask_sqlalchemy

EXPOSE 5000

CMD ["python", "app.py"]
