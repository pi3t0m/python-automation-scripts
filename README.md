# MongoDB Atlas Backup Tool

CLI tool do backupu kolekcji z Atlas do JSON/CSV. Buduje standalone exe via GitHub Actions.

## Użycie
1. Pobierz exe z Actions/Artifacts.
2. Ustaw env `MONGODB_URI`.
3. `./mongodb-backup --db culinary --collection recipes --output backup.csv`

## Setup lokalnie
pip install -r requirements.txt
python backup_mongo.py ...

Link do Atlas: dodaj IP whitelist i usera z read rights.
