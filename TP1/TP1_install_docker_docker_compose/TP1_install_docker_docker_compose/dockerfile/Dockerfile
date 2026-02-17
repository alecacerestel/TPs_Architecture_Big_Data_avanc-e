FROM python:slim-bullseye
LABEL version=v1.0.0
LABEL app=my-app
ENV FLASK_APP=app.py
ENV FLASK_ENV=dev
WORKDIR /app
COPY . .
RUN pip3 install -r requirements.txt
EXPOSE 5000
CMD ["flask", "run", "--host=0.0.0.0"]
