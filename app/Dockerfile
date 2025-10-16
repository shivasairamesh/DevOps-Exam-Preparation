FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install flask pyyaml
EXPOSE 5000
CMD ["python", "app.py"]

