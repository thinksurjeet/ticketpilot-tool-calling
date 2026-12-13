# Gemini Tool Calling — Building the Foundation of AI Agents

A practical implementation of LLM Tool Calling (Function Calling) using Python and Google's Gemini API.

This project is part of Week 1 of my AI Engineer internship at SkillMe. It explores how an LLM can interact with external Python functions to retrieve real data instead of relying entirely on its internal knowledge.



## Overview

Large Language Models can understand questions and generate responses, but they cannot independently access arbitrary external systems or execute your application's Python functions.

Tool Calling bridges this gap.

It allows an LLM to identify when an external function is needed, generate the required arguments, and request its execution. The application executes the function and returns its result to the model, which then generates a final response.

This project demonstrates that workflow through a simple order status lookup system powered by Gemini.

## What I Built

- Integrated Google's Gemini API using the Python SDK.
- Created a Python tool function named `lookup_order_status`.
- Implemented a sample order database containing six orders.
- Defined a function declaration and parameter schema for Gemini.
- Implemented manual function calling with automatic function calling disabled in the initial request.
- Extracted function names and arguments from Gemini responses.
- Executed the corresponding Python function through a tool registry.
- Returned structured function results to Gemini for final response generation.
- Handled unknown order IDs through structured error responses.
- Configured environment variables to keep API credentials outside the source code.

## How Tool Calling Works

The implementation follows a manual tool-calling workflow:

1. User Request:** The user asks a question about an order.
2. Model Processing:** Gemini receives the request along with the available tool declaration.
3. Function Call:** Gemini identifies the required function and generates its arguments.
4. Tool Execution:** Python extracts the arguments and executes the corresponding function.
5. Function Response:** The execution result is sent back to Gemini.
6. Final Response:** Gemini uses the returned information to generate a natural-language answer.

## Project Structure

```text
tool-calling-guide/
│
├── tools/
│   ├── __init__.py
│   └── order_tools.py
│
├── examples/
│   └── gemini_tool_calling.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Google Gemini API | LLM integration |
| Google Gen AI SDK | Model interaction and function declarations |
| python-dotenv | Environment variable management |
| JSON | Structured tool arguments and results |

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/tool-calling-guide.git

cd tool-calling-guide
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
MODEL_NAME=gemini-2.0-flash
```

Replace `your_gemini_api_key` with your actual Gemini API key.

You can obtain an API key through [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never commit your actual `.env` file or expose your API key publicly.

### 5. Run the Project

From the project root, execute:

```bash
python -m examples.gemini_tool_calling
```

## Example Execution

The project includes two test scenarios.

### Test 1: Existing Order

**Input:**
```text
What's the status of order A123?
```

**Expected Tool Result:**
```json
{
    "order_id": "A123",
    "status": "shipped",
    "item": "Wireless Headphones",
    "eta": "2026-12-15",
    "tracking": "TRK998877"
}
```

Gemini uses this result to generate a natural-language response about the order.

### Test 2: Unknown Order

**Input:**
```text
What's the status of order Z999?
```

**Expected Tool Result:**
```json
{
    "order_id": "Z999",
    "error": "Order not found"
}
```

This demonstrates how the application handles an order that does not exist in the sample database.

## Key Concepts Learned

Through this implementation, I explored the following AI engineering concepts:

- **Function Declaration:** Describing available Python functions to an LLM.
- **Tool Schema:** Defining the parameters and expected input structure.
- **Function Calling:** Allowing the model to request external function execution.
- **Argument Extraction:** Retrieving function names and arguments from model responses.
- **Tool Registry:** Mapping function names to their corresponding Python implementations.
- **Manual Execution:** Executing the requested function within the application.
- **Function Response:** Returning execution results to the model.
- **Grounded Responses:** Generating answers using information returned by external functions.

## Learning Outcome

This project helped me understand how LLMs interact with external Python functions and how tool calling forms an important building block for AI agents.

Rather than treating an LLM as only a text-generation system, tool calling enables applications to connect language models with external data and executable functionality.

---

## Acknowledgment

Part of my ongoing learning journey as an **AI Engineer Intern at SkillMe**.

Focused on learning, experimenting, and building practical AI systems.

**Learning → Building → Improving**

---

*This project uses sample order data for demonstration purposes. It is an educational implementation, not a production order management system.*