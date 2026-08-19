# ✦ Nexus AI

> **Don't choose the tool. Just tell Nexus what you need.**

Nexus AI is an autonomous AI tool agent that understands natural-language requests, decides which tool is required, executes that tool, and returns the result conversationally.

Instead of making users select different tools manually, Nexus lets the AI decide what action should be performed.

---

## 🚀 Features

### 🧮 Calculator
Performs mathematical operations including:

- Addition
- Subtraction
- Multiplication
- Division
- Percentages
- Powers

**Example:**

> Calculate 125 × 37

---

### 🌦️ Weather

Provides current weather information for a requested city.

Includes:

- Temperature
- Humidity
- Wind speed
- Weather condition

**Example:**

> What's the weather in Mumbai?

---

### ≋ Text Utility

Provides useful text-processing operations:

- Word count
- Character count
- Uppercase
- Lowercase
- Reverse

**Example:**

> Count the words in "Nexus is an autonomous AI agent"

---

### ⇄ Currency Converter

Converts currencies using live exchange-rate data.

**Examples:**

> Convert 100 USD to INR

> How much is 5000 INR in USD?

---

## 🤖 How Nexus Works

The user simply describes what they want.

```text
             User
               │
               ▼
      Natural Language
               │
               ▼
        Gemini AI Agent
               │
       ┌───────┼────────┐
       │       │        │
       ▼       ▼        ▼
   Calculator Weather  Text
       │       │        │
       └───────┼────────┘
               │
               ▼
        Currency API
               │
               ▼
          Tool Result
               │
               ▼
         Gemini Response
               │
               ▼
             User
