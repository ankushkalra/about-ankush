#!/bin/bash
set -e

psql_db() {
  psql -tAq -v ON_ERROR_STOP=1 
}

until pg_isready -q; do
  sleep 1;
done

if ! echo "SELECT 1;" | psql_db > /dev/null; then
  echo "Error: failed to connect to Postgres" >&2
  exit 1
fi

echo "Connected to Postgres"

echo "CREATE TABLE IF NOT EXISTS schema_migrations (filename TEXT PRIMARY KEY);" | psql_db

for file in migrations/*.sql; do
  done=$(echo "SELECT 1 FROM schema_migrations WHERE filename = '$file';" | psql_db)
  
  if [ "$done" = "1" ]; then
    echo "skip       $file"
  else
    echo "running $file"
    psql_db < "$file"
    echo "INSERT INTO schema_migrations (filename) VALUES ('$file');" | psql_db
  fi
done

