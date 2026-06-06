# AI Interview Tool

This project was created as a simplified version of Anthropic's Interviewer.
The goal is to conduct short AI-generated interviews on a selected topic and generate a summary of the discussion.

The application uses a local Llama 3.1 model through Ollama. During the interview, questions are generated dynamically based on previous answers instead of following a fixed questionnaire.

## What the application does

* lets the user choose a topic
* generates interview questions using an LLM
* asks follow-up questions based on previous responses
* stores the interview transcript
* generates a final report and basic sentiment analysis
* saves the results as a JSON file

## Project structure

```text
adaptive_ai_interviewer/
├── main.py
├── interview.py
├── llm_client.py
├── prompts.py
├── analysis.py
├── storage.py
├── requirements.txt
└── interviews/
```

## Installation

Install Ollama and download the model:

```bash
ollama pull llama3.1
```

Install the required Python package:

```bash
pip install -r requirements.txt
```

## Running the project

```bash
python main.py
```

## Docker Compose

The project also includes an optional Docker Compose configuration.

Start Ollama:

```bash
docker compose up -d ollama
```

Download the model:

```bash
docker compose exec ollama ollama pull llama3.1
```

Run the application:

```bash
docker compose run --rm app
```

## Output

After each interview, a JSON file is generated in the `interviews` folder containing:

* interview configuration
* questions and answers
* generated summary
* sentiment analysis
* interview statistics

## Notes

This project was designed as a small prototype focused on prompt design and adaptive interviewing rather than a production-ready application.
