
# SupportSphere
### AI-Powered Customer Support Assistant

## 1. Project Overview

SupportSphere is an AI-powered customer support assistant designed to help customers retrieve their order information using natural language.

The project demonstrates Python functions, JSON tool schemas, and LLM function calling.

## 2. Business Problem

Customers often need to contact support teams to check their order status. This can increase support workload and response time.

SupportSphere aims to automate basic order-status queries.

## 3. Features

- Order lookup using Order ID.
- Python-based order lookup function.
- JSON function tool schema.
- LLM integration using OpenAI Responses API.
- Handles unknown order IDs.
- Automated unit tests.

## 4. Technologies Used

- Python
- JSON
- OpenAI API
- python-dotenv
- Unittest
- Git and GitHub

## 5. Project Structure

```text
SupportSphere/
│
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

Install Python and required libraries.

```bash
py -m pip install openai python-dotenv
```

## 7. API Configuration

Create a `.env` file in the project folder.

Add your approved API key:

```text
OPENAI_API_KEY=your_api_key_here
```

Never upload your real API key to GitHub.

## 8. Run the Project

```bash
py main.py
```

Enter a customer question, for example:

```text
What is the status of order SS101?
```

## 9. Run Tests

```bash
py -m unittest discover -s tests -v
```

## 10. Current Project Status

The Python order lookup function and its automated tests are implemented.

The live LLM integration requires an approved OpenAI API key and a successful end-to-end test.

## 11. Future Improvements

- Add more customer support tools.
- Connect a larger order database.
- Add conversation history.
- Improve error handling.

## 12. Author

Created as an AI Engineering Internship project.
