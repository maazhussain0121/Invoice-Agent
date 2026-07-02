# Invoice-Agent

Invoice-Agent is an AI-powered invoice extraction tool that reads PDF or image invoices, pulls key fields such as vendor name, invoice number, date, item details, quantity, rate, and amount, and stores the structured output in a database.

It uses FastAPI for the backend, LangChain with Azure OpenAI for document understanding, and a simple frontend for file upload and preview.

## Features

- Upload PDF or image invoices
- Extract structured invoice data with AI
- Validate required fields
- Save extracted results to the database

## Evaluation

The project also includes an evaluation step that compares extracted invoice data against a reference dataset. It checks each invoice field and marks it as a match or mismatch, which helps measure extraction accuracy and identify errors.

## Tech Stack

- FastAPI
- LangChain
- Azure OpenAI
- HTML, CSS, JavaScript