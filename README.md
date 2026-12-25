# 🤖 Intelligent Maintenance Agent

An AI-powered industrial equipment complaint classification and prioritization system built with **React, Flask, Gemini API, and MySQL**.

The application accepts equipment complaints in natural language, identifies the failure category, assigns a priority level, and stores the results in a MySQL database for future reference.

## 📌 Project Overview

In industrial environments, equipment problems need to be identified and prioritized quickly. Manually reviewing every complaint can delay maintenance activities.

The Intelligent Maintenance Agent uses Google's Gemini API to analyze equipment complaints and generate structured classification results.

It classifies complaints into four categories:

- Electrical
- Mechanical
- Sensor
- Unknown

It also assigns one of three priority levels:

- Low
- Medium
- High

High-risk complaints are flagged for human inspection.

## ✨ Key Features

- **AI-powered complaint classification:** Analyzes natural-language equipment complaints using Gemini.
- **Automatic priority assignment:** Assigns Low, Medium, or High priority.
- **Structured JSON responses:** Validates AI-generated responses before processing.
- **MySQL integration:** Stores complaints and their classification results.
- **Dashboard overview:** Displays total complaints, open complaints, high-priority cases, and inspection-required cases.
- **Complaint history:** Displays previously submitted complaints with timestamps and classification details.
- **Inspection alerts:** Visually highlights complaints that require inspection.
- **REST API:** Provides endpoints for complaint submission, history, individual records, and health checks.
- **Error handling:** Handles invalid inputs, AI failures, and database errors.
- **Automated testing:** Uses pytest to test important backend scenarios.

## 🖥️ Application Screenshots

### 1. Dashboard Overview

Displays complaint statistics and provides access to the complaint submission and classification sections.

![Dashboard Overview](docs/screenshots/dashboard-overview.webp)

### 2. New Complaint Submission

Users can enter equipment complaints in natural language and submit them for AI-based classification.

![Complaint Form](docs/screenshots/complaint-form.webp)

### 3. Complaint History

Displays stored complaints with their IDs, submission dates, categories, priority levels, and statuses. High-priority complaints requiring inspection are highlighted.

![Complaint History](docs/screenshots/complaint-history.webp)

## 🏗️ System Architecture

```text
                 React Frontend
                       |
                     Axios
                       |
                       v
                  Flask REST API
                       |
          +------------+------------+
          |            |            |
          v            v            v
       models.py  classifier.py  database.py
          |            |            |
          v            v            v
      Pydantic      Gemini API     MySQL
      Validation    + Prompt       Database
                       |
                       v
                Structured JSON
                       |
                       v
                Pydantic Validation
                       |
                       v
                 Store Result
                       |
                       v
                React Dashboard
```

### Complaint Processing Workflow

1. User submits an equipment complaint.
2. Flask receives the complaint through the REST API.
3. Pydantic validates the input.
4. The classifier sends the complaint to Gemini.
5. Gemini returns the category, priority, and classification details.
6. The response is validated before being accepted.
7. The complaint and classification are stored in MySQL.
8. The API returns the structured result to React.
9. The dashboard displays the classification and updates complaint history.

## 🛠️ Technologies Used

| Component | Technologies |
|---|---|
| Frontend | React.js, HTML, CSS, JavaScript |
| Build Tool | Vite |
| HTTP Client | Axios |
| Backend | Python, Flask |
| AI Integration | Gemini API, `google-genai` |
| Validation | Pydantic |
| Database | MySQL |
| Database Connector | MySQL Connector |
| Configuration | python-dotenv |
| Testing | pytest |
| API Testing | Postman |

## 📂 Project Structure

```text
intelligent-maintenance-agent/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── classifier.py
│   ├── database.py
│   ├── models.py
│   ├── prompt.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── database/
│   │   └── schema.sql
│   └── tests/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   ├── package.json
│   └── .env.example
│
├── docs/
│   ├── screenshots/
│   ├── assumptions.md
│   ├── tradeoffs.md
│   └── production_improvements.md
│
├── samples/
│   ├── sample_input.json
│   └── sample_output.json
│
├── .gitignore
├── LICENSE
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

Install the following before running the application:

- Python 3.10 or higher
- Node.js 20 or higher
- MySQL 8
- MySQL Workbench
- Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/poorneswar999/intelligent-maintenance-agent.git

cd intelligent-maintenance-agent
```

### 2. Configure MySQL Database

1. Open MySQL Workbench.
2. Connect to your local MySQL server.
3. Open `backend/database/schema.sql`.
4. Execute the SQL script.

The application can also create the database and table at startup if the configured MySQL user has the required permissions.

### 3. Configure Gemini API

Generate an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create the backend environment file:

```powershell
cd backend
copy .env.example .env
```

Configure the required values in `backend/.env`:

```env
GEMINI_API_KEY=your_gemini_api_key
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=maintenance_agent
```

Use the actual variable names provided in your `.env.example` file. Never commit your real API key or database password.

### 4. Start the Flask Backend

Open PowerShell inside the `backend` folder.

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt

python app.py
```

Backend URL:

```text
http://127.0.0.1:5000
```

### 5. Start the React Frontend

Open a second terminal.

```powershell
cd frontend

npm install

copy .env.example .env

npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

The frontend communicates with the Flask backend through Axios.

## 🔗 REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/complaints` | Submit and classify a new complaint |
| GET | `/api/complaints` | Retrieve all complaints |
| GET | `/api/complaints/<id>` | Retrieve a specific complaint |
| GET | `/api/health` | Check backend and database health |

### Example API Request

**POST** `/api/complaints`

Request body:

```json
{
  "complaint": "Motor wiring is damaged"
}
```

The API returns a structured classification response containing the complaint details, category, priority, and inspection information according to the application's response schema.

### Example cURL Request

```bash
curl -X POST http://127.0.0.1:5000/api/complaints \
-H "Content-Type: application/json" \
-d "{\"complaint\":\"Motor wiring is damaged\"}"
```

## 🧪 Testing

Run backend tests using pytest:

```powershell
cd backend

python -m pytest
```

The automated tests use mocked Gemini and database dependencies.

Test scenarios include:

- Valid complaint submissions
- Empty and invalid inputs
- AI service failures
- Database failures
- Invalid AI-generated JSON
- Complaint classification examples

These tests validate application behavior; they do not establish the real-world classification accuracy of Gemini.

## 🔐 Security and Reliability

- API keys and database credentials are stored in environment variables.
- Pydantic validates incoming complaint data.
- AI-generated responses are validated before database storage.
- SQL queries use parameterized statements.
- Error handling covers AI and database failures.
- Frontend environment variables are not used to store private API credentials.

## ⚠️ Important Note

AI-generated categories and priorities are decision-support suggestions, not a substitute for professional maintenance inspection.

High-risk equipment complaints should be reviewed by qualified maintenance personnel before taking operational action.

## 📚 Additional Documentation

- [Project Assumptions](docs/assumptions.md)
- [Technical Trade-offs](docs/tradeoffs.md)
- [Future Production Improvements](docs/production_improvements.md)

## 🚀 Future Improvements

Potential enhancements include:

- Equipment-specific maintenance recommendations.
- Integration with real-time IoT sensor data.
- Maintenance work-order management.
- Role-based access for maintenance teams.
- Notifications for high-priority complaints.
- Complaint status updates and resolution tracking.
- Deployment to a cloud environment.

## 👨‍💻 Author

**Poorneswar Yalavarthi**

GitHub: [poorneswar999](https://github.com/poorneswar999)

---

⭐ If you find this project useful, consider giving the repository a star.