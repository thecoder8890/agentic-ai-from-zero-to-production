FROM python:3.12-slim
WORKDIR /app
RUN groupadd -g 10001 app && useradd -u 10001 -g 10001 -m app && mkdir -p /data && chown 10001:10001 /data
COPY app/ /app/app/
USER 10001:10001
EXPOSE 8080
CMD ["python3", "-m", "app.main"]
