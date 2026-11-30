# Smart Messaging Application with Secure Authentication

## Overview
A Python and Flask messaging application with SQL Server-backed data management, REST API endpoints, and security features including AES encryption and session-based authentication.

## Technologies
Python · Flask · Microsoft SQL Server · REST APIs · AES Encryption

## Main Components
- User login validation and session management.
- Message creation and retrieval workflows.
- Relational storage for user and message data.
- REST API endpoints for backend communication.
- AES encryption for data protected by the implementation.

## Workflow
1. A user submits authentication details.
2. The backend validates the login request.
3. An authenticated session is established.
4. The user interacts with messaging endpoints.
5. Message and account data are handled through SQL Server.

## Suggested Repository Layout
```text
app/             # Flask application
routes/          # REST API routes, if separated
database/        # SQL scripts and data-access layer
templates/       # HTML templates, if used
static/          # CSS and client-side assets, if used
tests/           # Automated tests, if available
requirements.txt
README.md
```

## Setup
1. Clone the repository and create a Python virtual environment.
2. Add the actual dependencies to `requirements.txt`.
3. Create the SQL Server database and apply your schema.
4. Configure database settings and the Flask secret using environment variables.
5. Start the app using the entry point in your source code.

Never commit passwords, database credentials, encryption keys, session secrets, or `.env` files. Use placeholders in `.env.example`.

## Security Notes
Use password hashing for login passwords; reversible encryption is not a substitute. Keep encryption keys outside source control, use HTTPS in deployment, and authorize access to message endpoints.

## Testing
Document authentication, session, API, database, and encryption tests actually performed. Specify the AES mode and key-management approach only if confirmed in your code.
