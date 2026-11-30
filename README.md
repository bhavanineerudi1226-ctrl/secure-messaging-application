# Smart Messaging Application with Secure Authentication

A Flask messaging demo with account registration, password hashing, authenticated sessions, a REST API, SQLAlchemy persistence, and AES-256-GCM encryption for message contents.

## Features
- User registration and login
- Passwords stored as Werkzeug password hashes (never plaintext)
- Encrypted message content using AES-GCM authenticated encryption
- SQLAlchemy database models
- Inbox and message-sending interface
- JSON REST endpoints

## Tech stack
Python, Flask, Flask-SQLAlchemy, SQLite by default, optional Microsoft SQL Server, REST APIs, AES-GCM.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```
Set environment variables before running. PowerShell:
```powershell
$env:SECRET_KEY="use-a-long-random-secret"
$env:MESSAGE_KEY="use-another-long-random-secret"
python app.py
```
macOS/Linux:
```bash
export SECRET_KEY="use-a-long-random-secret"
export MESSAGE_KEY="use-another-long-random-secret"
python app.py
```
Open http://127.0.0.1:5000. Register two users in separate browser sessions to test messaging.

## REST API
- `POST /api/messages` JSON: `{"to":"recipient_username","message":"hello"}`
- `GET /api/messages` returns the signed-in user's messages

## SQL Server
SQLite is used by default for easy local setup. To use SQL Server, install the appropriate ODBC driver and `pyodbc`, then set `DATABASE_URL` to a SQLAlchemy SQL Server connection URI. Never commit database credentials.

## Tests
```bash
pytest
```

## Security notes
This is a learning project, not production-ready end-to-end encryption. The server holds the message key and can decrypt stored messages. Use HTTPS, CSRF protection, rate limiting, secure cookie settings, key rotation, authorization reviews, and a proper secret manager before deployment. The default development secret must be replaced.
