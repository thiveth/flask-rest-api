# Flask REST API

A REST API built with Python, Flask backed by SQLite.

## Endpoints

### GET /players
Returns all players in the database

### GET /players/<name>
Returns a single player by name

### POST /players
Creates a new player.
**Body:**
```json
{"name": "John", "balance": 1000}
```

### PUT /players/<name>
Update's a players' balance.
**Body:**
```json
{"balance": 1000}
```

### DELETE /players/<name>
Deletes a player by name

## Testing
Enpoints were tested using Postman.

## Tech Stack
- Python
- Flask
- SQLite3

## What I learned
- How to use Postman to test API Endpoints
- How Flask.jsonify works to handle returning json raw text to the browser
- The template to building a REST API