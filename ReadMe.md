# Learning Path Generator - LangChain Single Agent Project

## How it works

```
User will provide new skill name which he/she wants to learn and their current level (beginner/intermediate)
       |
       v|
  [Agent thinks: "I need to create a structured learning plan to learn the skill provided by user"]
       |
       v
  [Tool: create_learningplan] --> creates a structured module based learning plan and also provides study resources
       |
       v
  [Agent thinks: "Now I should create week by week learning plan and every weeks outcome."]
       |
       v
  [Tool: create_weekly_schedule] --> writes weekly learning plan
       |
       v
  Final weekly learning plan returned to user


## Prerequisites

- Python 3.10 or higher
- An OpenAI API key ([get one here](https://platform.openai.com/api-keys))

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/AvanishT18/LearningPathGenerator.git
cd LearningPathGenerator

```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Copy the example env file and add your real key:

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder with your actual OpenAI API key:

```
OPENAI_API_KEY=sk-your-actual-key-here
```

## Run

```bash
python LearningPlanGenerator.py
```

You'll see an interactive prompt:

```
============================================================
  LEARNING PLAN GENERATOR AGENT
  Powered by LangChain + OpenAI
============================================================

Describe the skill you want to learn and your current skill level,
and the agent will create a structured learning plan for you.

Type 'quit' to exit.

Your desired skill: 

```

Type your desired skill which you want to learn (e.g., `Agentic AI`) and the agent will generate a learning plan. You'll also see detailed logs showing the agent's reasoning and tool calls.

## Example

**Input:**
```
Your desired skill: sql
Your current skill level (beginner/intermediate): beginner
```

**Output:**
```
============================================================
YOUR STRUCTURED LEARNING PLAN:
============================================================
Here is your detailed weekly schedule for learning SQL as a beginner:

### Week 1: Introduction to SQL and Databases
- **Learning Goals:**
  - Understand what SQL is and its role in data management.
  - Learn about databases, particularly relational databases, and their importance.
- **Daily Hours:** 1 hour
- **Resources:**
  - Read "SQL For Dummies" (Introduction and Chapter 1)
  - Watch relevant sections from Coursera's "SQL for Data Science"
  - Explore basic SQL concepts on W3Schools SQL Tutorial
- **Practice:**
  - Use W3Schools' online editor to practice simple SQL queries.

### Week 2: Basic SQL Commands
- **Learning Goals:**
  - Master basic SQL commands including CREATE, DROP, ALTER (DDL).
  - Learn to manipulate data using INSERT, UPDATE, DELETE (DML).
  - Understand how to query data using SELECT (DQL).
- **Daily Hours:** 1.5 hours
- **Resources:**
  - Read "Learning SQL" by Alan Beaulieu (Chapters on DDL and DML)
  - Complete the relevant sections in Codecademy's "Learn SQL"
  - Practice queries on SQLZoo.
- **Practice:**
  - Focus on hands-on exercises in SQLZoo and Codecademy to solidify command usage.

### Week 3: Working with Tables and Relationships
- **Learning Goals:**
  - Understand the use of primary keys and foreign keys.
  - Learn to create and manipulate tables.
  - Explore relationships between tables (One-to-One, One-to-Many, Many-to-Many).
- **Daily Hours:** 1.5 hours
- **Resources:**
  - Read "SQL in 10 Minutes, Sams Teach Yourself" relevant sections.
  - Engage with the course "SQL - MySQL for Data Analytics and Business Intelligence" on Udemy.
- **Practice:**
  - Create your own tables and define relationships in a sample database.

### Week 4: SQL Functions and Operators
- **Learning Goals:**
  - Learn to utilize various SQL functions (String, Numeric, Date).
  - Understand and apply different SQL operators.
  - Use WHERE clause to filter queries effectively.
- **Daily Hours:** 1.5 hours
- **Resources:**
  - Watch "SQL Essential Training" on LinkedIn Learning focusing on functions and operators.
  - Practice on HackerRank SQL Practice problems.
- **Practice:**
  - Work through scenarios on HackerRank to apply functions and operators in different queries.

### Week 5: Advanced SQL Queries
- **Learning Goals:**
  - Master different types of joins (INNER, LEFT, RIGHT, FULL).
  - Understand subqueries and nested queries.
  - Learn about grouping and aggregation functions.
- **Daily Hours:** 2 hours
- **Resources:**
  - Read "SQL Cookbook" by Anthony Molinaro focusing on advanced querying techniques.
  - Complete "Joining Data in SQL" on DataCamp.
- **Practice:**
  - Execute complex queries on DataCamp and develop similar queries on personal projects.

### Week 6: Database Design and Best Practices
- **Learning Goals:**
  - Understand the principles of database normalization.
  - Learn about indexes and their effect on performance.
  - Study best practices in SQL programming.
- **Daily Hours:** 2 hours
- **Resources:**
  - Engage with the Pluralsight course "Designing a SQL Database."
  - Attend the webinar "SQL Database Performance Tuning for Developers."
- **Practice:**
  - Design a normalized database schema for a hypothetical application.
  - Implement indexing on your database and observe performance changes.

This schedule is designed to help you progress from basic understanding to more complex SQL operations and best practices. Stick to this plan and utilize the resources provided for an effective learning experience. Happy learning!
```

## Project Structure

```
.
├── LearningPlanGenerator.py   # Main agent code (fully commented)
├── requirements.txt     # Python dependencies
├── .env.example         # API key template
├── .gitignore           # Keeps secrets and venv out of git
└── README.md            # This file
```
