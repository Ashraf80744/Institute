FROM alpine:3.18.2

RUN apk add python3
RUN apk add py3-pip

RUN pip install flask 
RUN pip install redis

WORKDIR /app .

# Copy requirements and install dependencies
COPY app.py .
COPY templates/ templates/


CMD ["python3", "app.py"]
