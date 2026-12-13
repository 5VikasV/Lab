FROM python:3.11-slim

WORKDIR /app

ARG APP_VERSION=v1
ENV APP_VERSION=${APP_VERSION}

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.address=0.0.0.0"]