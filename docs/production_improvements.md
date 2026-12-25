# Production improvements
- Authentication and role-based access; rate limiting; HTTPS.
- Human approval and override of classifications, with status changes (Open, In progress, Closed).
- Audit logs recording model name, prompt version and every edit.
- Equipment IDs and per-asset maintenance history.
- Email, SMS or chat notifications for High priority.
- Monitoring of latency, errors, cost and model accuracy against a labelled complaint set.
- Gunicorn or Waitress, connection pooling, job queue with retries, pagination, migrations, backups.
- Personal data redaction before sending text to the AI service.
