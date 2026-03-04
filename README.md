# Secret Santa Bot 🎅

Bot Telegram per organizzare estrazioni di Babbo Natale segreto tra gruppi di persone.

## Funzionalità

- Creazione di gruppi tramite link di invito
- Gestione condizioni di esclusione (es. "A non può essere il Babbo Natale di B")
- Estrazione casuale rispettando le condizioni
- Risultato spoiler-free tramite messaggi nascosti di Telegram
- Report admin con statistiche d'utilizzo

## Setup

### Prerequisiti

- Python 3.12+
- Un token bot Telegram (da [@BotFather](https://t.me/BotFather))

### Configurazione

Copia il file di esempio e inserisci i tuoi dati:

```bash
cp config.json.example config.json
```

Modifica `config.json` con il tuo token e il tuo ID Telegram:

```json
{
    "ADMIN_ID": 12345678,
    "BOT_TOKEN": "IL_TUO_TOKEN_QUI"
}
```

### Esecuzione locale

```bash
pip install -r requirements.txt
python main.py
```

### Docker

```bash
docker build -t secret-santa .
docker run -v ./config.json:/app/config.json -v ./data:/app/data -v ./logs:/app/logs secret-santa
```

### Docker Compose (deploy)

```bash
docker compose up -d
```

## Comandi Bot

| Comando   | Descrizione                                |
|-----------|--------------------------------------------|
| `/start`  | Avvia il bot / entra in un gruppo           |
| `/cancel` | Esci dal gruppo corrente                    |
| `/info`   | Mostra informazioni d'uso (report per admin)|
