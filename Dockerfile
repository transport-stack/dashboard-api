# https://testdriven.io/blog/dockerizing-django-with-postgres-gunicorn-and-nginx/


###########
# BUILDER #
###########

# pull official base image
FROM python:3.11-slim as builder

# set work directory
WORKDIR /usr/src/app

# set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# lint
RUN pip install --upgrade pip
# RUN pip install flake8==3.9.2
# COPY . .
# RUN flake8 --ignore=E501,F401 .

# install dependencies
COPY ./requirements.txt .
RUN pip wheel --no-cache-dir --no-deps --wheel-dir /usr/src/app/wheels -r requirements.txt
RUN pip wheel --no-cache-dir --no-deps --wheel-dir /usr/src/app/wheels gunicorn


#########
# FINAL #
#########

# pull official base image
FROM python:3.11-slim
ENV TZ="Asia/Kolkata"

# create directory for the dev user
RUN mkdir -p /home/dev

# create the dev user
RUN adduser --system --group dev

# create the appropriate directories
ENV HOME=/home/dev
ENV APP_HOME=/usr/src/app
RUN mkdir -p $APP_HOME
WORKDIR $APP_HOME

# install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends libpq5 && rm -rf /var/lib/apt/lists/*
COPY --from=builder /usr/src/app/wheels /wheels
COPY --from=builder /usr/src/app/requirements.txt .
RUN pip install --no-cache /wheels/*

# copy project
COPY . $APP_HOME

# collect static files
RUN python manage.py collectstatic --no-input --clear

# chown all the files to the dev user
RUN chown -R dev:dev $APP_HOME

# make entrypoint executable
RUN sed -i 's/\r$//g' $APP_HOME/entrypoint.sh && chmod +x $APP_HOME/entrypoint.sh

# change to the dev user
USER dev

# run entrypoint.sh
ENTRYPOINT ["/usr/src/app/entrypoint.sh"]