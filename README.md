# TODOs Backend

Muistilista-backend Playwright-demoon.

## Käynnistys
Luo virtuaaliympäristö, asenna riippuvuudet ja:
```
fastapi dev server.py
```
Palvelin kuuntelee osoitteessa http://localhost:8000
Dokumentaatio osoitteessa http://localhost:8000/docs

## Endpointit
### GET /todos/
Palauttaa muistilistan tapahtumat

### POST /todo/
Luo tapahtuman bodyssä olevan JSON-datan perusteella

### DELETE /todo/
Poistaa tapahtuman kyselyparametrissa ```id``` olevan tunnisteen perusteella

## Docker
```
docker compose up
```