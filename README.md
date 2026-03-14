# LLM-Powered Prompt Router for Intent Classification

## Overview

This project implements an **LLM-powered prompt router** that classifies a user's intent and routes the request to specialized AI personas. Instead of using one large generic prompt, the system first determines what the user wants and then forwards the request to the most suitable expert prompt.

The application follows a **two-step architecture**:

1. **Intent Classification** – A lightweight LLM call determines the user's intent.
2. **Prompt Routing** – Based on the detected intent, the system selects a specialized expert prompt to generate the final response.

This design improves response quality, modularity, and scalability.

---

## Features

* Intent classification using an LLM
* Four specialized AI personas:

  * **Code Expert**
  * **Data Analyst**
  * **Writing Coach**
  * **Career Advisor**
* Intent-based routing system
* Error handling for malformed JSON and API failures
* Local fallback classifier when API fails
* JSON logging of all requests
* Command Line Interface (CLI) for interaction

---

## Project Structure

```
llm_prompt_router/
│
├── app.py               # Main CLI application
├── classifier.py        # Intent classification logic
├── router.py            # Routing logic for expert prompts
├── prompts.py           # System prompts for AI personas
├── logger.py            # Logging functionality
├── route_log.jsonl      # Request log file
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## How It Works

### Step 1 – Intent Classification

The system analyzes the user message and classifies it into one of the following categories:

* `code`
* `data`
* `writing`
* `career`
* `unclear`

The classifier returns structured JSON:

```
{
  "intent": "code",
  "confidence": 0.92
}
```

---

### Step 2 – Prompt Routing

Based on the detected intent, the router selects a corresponding expert prompt.

Example routing:

| Intent  | Persona        |
| ------- | -------------- |
| code    | Code Expert    |
| data    | Data Analyst   |
| writing | Writing Coach  |
| career  | Career Advisor |

If the intent is **unclear**, the system asks the user for clarification.

---

## Logging

All requests are logged in **route_log.jsonl**.

Each log entry includes:

* intent
* confidence score
* user message
* final response

Example:

```
{"intent":"code","confidence":0.82,"user_message":"sort list python","final_response":"Use sorted()..."}
```

---

## Installation

1. Clone or download the project.

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Set your OpenAI API key:

Windows:

```
set OPENAI_API_KEY=your_api_key
```

Linux/Mac:

```
export OPENAI_API_KEY=your_api_key
```

---

## Running the Application

Start the CLI program:

```
python app.py
```

Example interaction:

```
User: how do i sort a list in python?

Detected Intent: {'intent': 'code', 'confidence': 0.91}

AI: You can sort a list in Python using sorted() or list.sort().
```

---

## Error Handling

The system gracefully handles errors such as:

* Invalid JSON responses from the LLM
* API connection failures
* Insufficient API quota

If an API error occurs, the system automatically switches to a **local fallback classifier** so the application continues to function.

---

## Example Test Inputs

```
how do i sort a list of objects in python?
explain this sql query
This paragraph sounds awkward
I'm preparing for a job interview
what's the average of these numbers: 12, 45, 23
Can you write me a poem about clouds?
Rewrite this sentence professionally
I'm not sure what to do with my career
```

---

## Technologies Used

* Python
* OpenAI API
* JSON logging
* Prompt Engineering
* Intent Classification
* CLI-based interface

---

## Key Concepts Demonstrated

* Prompt engineering
* Intent classification
* AI persona design
* System architecture for AI applications
* Error handling and fallback systems
* Logging and observability

---

## Conclusion

This project demonstrates how modern AI applications use **intent-based prompt routing** instead of a single monolithic prompt. By separating classification and response generation, the system produces more accurate, specialized, and maintainable AI interactions.
