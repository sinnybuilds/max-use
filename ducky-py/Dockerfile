FROM python:3.12-slim
WORKDIR /app
COPY ducky ./ducky
ENV PORT=8000 DUCKY_DATA=/data/ducky.json
EXPOSE 8000
CMD ["python", "-m", "ducky.web"]
