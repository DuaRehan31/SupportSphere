# SupportSphere
### AI-Powered Customer Support Assistant

## 1. Project Overview
SupportSphere is an AI-powered customer support assistant that helps customers retrieve order information through natural language questions.

It demonstrates Python functions, JSON tool schemas, and LLM function calling using Google Gemini.

## 2. Business Problem
Customers frequently contact support teams to check order status. Automating these basic queries can reduce repetitive support workload and improve response time.

## 3. Features
- Order lookup using Order ID.
- Python-based order lookup function.
- Gemini function calling integration.
- JSON function declaration schema.
- Handles unknown order IDs.
- Automated unit tests.

## 4. Technologies Used
- Python
- Google Gemini API
- Google Gen AI SDK
- JSON
- python-dotenv
- unittest
- Git and GitHub

## 5. Project Structure
```text
SupportSphere/
├── orders.json
├── tools.py
├── tool_schema.json
├── main.py
├── .env.example
├── .gitignore
├── README.md
└── tests/
    └── test_tools.py
```

## 6. Installation

Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

## 7. API Configuration

Create a `.env` file in the project folder.

Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Never upload your real API key to GitHub.

## 8. Run the Project

```bash
py main.py
```

Example customer question:

```text
What is the status of order SS101?
```

## 9. Run Automated Tests

```bash
py -m unittest discover -s tests -v
```

## 10. Testing Status

The project includes automated tests for:
- Existing order lookup.
- Lowercase order ID handling.
- Missing order ID handling.

All three automated tests have passed.

The Gemini integration has also been tested with successful order lookup and unknown order queries.

## 11. Future Improvements
- Add more customer support tools.
- Connect a larger order database.
- Add conversation history.
- Improve error handling.

## 12. Author

Created as an AI Engineering Internship project.
