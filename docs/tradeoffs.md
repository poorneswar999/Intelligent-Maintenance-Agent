# Trade-offs
- **Gemini:** required by the brief; supports a response schema and a low-cost Flash-Lite tier. It adds network latency, cost and an external dependency, and output can still be wrong, so Pydantic validates it.
- **Model name in `.env`:** models are retired over time, so no code change is needed to switch.
- **MySQL:** required by the brief; reliable, relational and easy to inspect in Workbench.
- **One linear workflow:** easier to test and audit than multiple agents or a framework.
- **Connection per request and synchronous AI calls:** simple, but limits throughput.
- **No automatic retry:** the user sees the failure and nothing partial is saved.
- **No pagination:** history and overview load all rows, acceptable for an assessment-sized data set.
