FROM postgres:17

# Определяем ARG переменные
ARG UID=1000
ARG GID=1000

USER root

# Создаем пользователя с переданными UID/GID
RUN groupadd -g $GID profile && \
    useradd -u $UID -g $GID -m profile

# Устанавливаем необходимые пакеты
RUN apt-get update && apt-get install -y \
    postgresql-17-cron \
    curl \
    wget \
    postgresql-contrib-17 \ 
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Скачиваем и устанавливаем pg_profile 4.8
RUN cd /tmp \
    && wget https://github.com/zubkov-andrei/pg_profile/releases/download/4.8/pg_profile--4.8.tar.gz \
    && tar xzf pg_profile--4.8.tar.gz --directory /usr/share/postgresql/17/extension/ \
    && rm -f pg_profile--4.8.tar.gz

# Меняем владельца данных PostgreSQL
RUN chown -R profile:profile /var/lib/postgresql
RUN chmod -R 777 /var/lib/postgresql

USER profile