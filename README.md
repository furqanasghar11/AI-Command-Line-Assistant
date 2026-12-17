# AI Command-Line Assistant

## Project Overview

A Python-based AI assistant developed as part of Day 7 of my Generative AI Internship at Big Brains. The project integrates the Google Gemini API to generate responses to user questions through a command-line interface.

## Features

- Google Gemini LLM integration
- Dynamic user input
- Continuous question-answer interaction
- Secure API key management
- Configurable temperature and output token limits
- Exception handling
- Exit command

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Python-dotenv

## Installation

1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Create a `.env` file.
4. Add `GEMINI_API_KEY=your_api_key`.
5. Run `python main.py`.

## Request and Response Flow

The assistant accepts a question from the user, sends it to the Gemini API using secure API key authentication, receives the generated response, and displays it in the terminal.

## Learning Outcomes

- Understanding LLM APIs
- API authentication and security
- Request and response handling
- Prompt experimentation
- Model parameter configuration
- Building an interactive AI assistant

## Developer

Furqan Asghar