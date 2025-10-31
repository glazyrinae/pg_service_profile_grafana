FROM postgres:18

# Определяем ARG переменные
ARG UID=1000
ARG GID=1000

USER root

# Создаем пользователя с переданными UID/GID
RUN groupadd -g $GID myuser && \
    useradd -u $UID -g $GID -m myuser

# Устанавливаем необходимые пакеты
RUN apt-get update && apt-get install -y \
    postgresql-18-cron \
    curl \
    wget \
    postgresql-contrib-18 \ 
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Скачиваем и устанавливаем pg_profile 4.10
RUN cd /tmp \
    && wget https://github.com/zubkov-andrei/pg_profile/releases/download/4.10/pg_profile--4.10.tar.gz \
    && tar xzf pg_profile--4.10.tar.gz --directory /usr/share/postgresql/18/extension/ \
    && rm -f pg_profile--4.10.tar.gz

# Меняем владельца данных PostgreSQL
RUN chown -R myuser:myuser /var/lib/postgresql
RUN chmod -R 777 /var/lib/postgresql

USER myuser