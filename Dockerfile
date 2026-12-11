FROM python:3.14
WORKDIR /app
COPY src/requirements.txt /app/requirements.txt
RUN pip install -r /app/requirements.txt
COPY src/app.py /app/app.py
EXPOSE 8080
CMD ["python", "/app/app.py"]
 
