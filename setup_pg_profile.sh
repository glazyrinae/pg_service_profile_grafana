#!/bin/bash
# chmod +x setup_pg_profile.sh
set -e  # завершать скрипт при любой ошибке

# Загружаем .env, если существует
if [ -f .env ]; then
    while IFS='=' read -r key value; do
        [[ -z "$key" || "$key" =~ ^# ]] && continue
        # Пропускаем системные/проблемные переменные
        if [[ "$key" != "UID" && "$key" != "EUID" && "$key" != "PPID" ]]; then
            export "$key=$value"
        fi
    done < <(grep -v '^#' .env)
fi

# Проверяем обязательные переменные
: "${POSTGRES_DB:?}"
: "${POSTGRES_USER:?}"

# Функция для выполнения SQL внутри контейнера
run_sql() {
    local sql="$1"
    echo "Выполняю: $sql"
    docker exec -i db_profile \
        psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "$sql"
    if [ $? -ne 0 ]; then
        echo "❌ Ошибка при выполнении запроса!"
        exit 1
    fi
}

# 1. Подготовка
run_sql "CREATE SCHEMA IF NOT EXISTS profile;"
run_sql "CREATE EXTENSION IF NOT EXISTS dblink;"
run_sql "CREATE EXTENSION IF NOT EXISTS pg_stat_statements;"
run_sql "CREATE EXTENSION IF NOT EXISTS pg_profile WITH SCHEMA profile;"
run_sql "DROP EXTENSION IF EXISTS pg_cron CASCADE;"

# 2. ALTER SYSTEM (отдельно!)
run_sql "ALTER SYSTEM SET cron.database_name = 'postgres';"

# 3. Перезагрузка конфигурации
run_sql "SELECT pg_reload_conf();"

# 4. Установка pg_cron
run_sql "CREATE EXTENSION IF NOT EXISTS pg_cron WITH SCHEMA pg_catalog;"

# 5. Задаем задание для pg_cron
run_sql "SELECT cron.schedule('take-sample-every-30min', '*/30 * * * *', 'SELECT profile.take_sample()')";
# просмотр заданий 
# SELECT * FROM cron.job;
# SELECT * FROM cron.job_run_details order by start_time desc limit 5;
# отмена заданий
# SELECT cron.unschedule(job_name);

# 6. Настройка сервера
# SELECT profile.create_server(
#     'prod_db',
#     'host=91.107.122.245 port=5432 dbname=blog user=blog password=blog',
#     max_sample_age := 14,
#     description := 'Production PostgreSQL server'
# );


# 7. Просмотр серверов
# SELECT profile.show_servers()

echo "✅ Настройка завершена успешно!"

