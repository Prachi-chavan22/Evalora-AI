
# 🎯 Evalora AI — Adaptive GenAI Interview Coach

An intelligent, adaptive AI-powered technical interview platform that conducts personalized mock interviews, evaluates candidate responses, dynamically adjusts question difficulty, and generates detailed performance reports.

Evalora AI leverages LangGraph, LangChain, Groq, GPT-OSS 120B, and Pydantic to deliver a stateful and interactive interview experience.

---

## 🚀 Key Features

- **Personalized Interviews:** Configure interviews based on job role, technical topic, difficulty level, and number of questions.
- **Dynamic Question Generation:** Generate technical questions in real time using an LLM instead of a predefined question bank.
- **Adaptive Difficulty:** Automatically increase, decrease, or maintain difficulty based on candidate performance.
- **Contextual Follow-up Questions:** Generate follow-up questions based on previous answers and identified knowledge gaps.
- **Intelligent Answer Evaluation:** Evaluate correctness, relevance, clarity, and technical depth.
- **Human-in-the-Loop:** Pause and resume interview execution using LangGraph interrupts.
- **Stateful Interview Management:** Maintain interview context, history, scores, and workflow checkpoints.
- **Structured LLM Outputs:** Validate generated questions, evaluations, and reports using Pydantic.
- **Performance Dashboard:** Visualize question-wise scores, performance trends, and difficulty progression.
- **Personalized Feedback:** Identify strengths, weaknesses, and recommended learning topics.
- **Downloadable Reports:** Export final interview reports in JSON format.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Prompt engineering and LLM integration |
| LangGraph | Stateful workflow orchestration |
| Groq API | LLM inference |
| GPT-OSS 120B | Question generation and evaluation |
| Pydantic | Structured output validation |
| Streamlit | Interactive frontend |
| Pandas | Performance data processing |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Candidate] --> B[Streamlit Frontend]
    B --> C[LangGraph Workflow]
    C --> D[Question Generation]
    C --> E[Answer Evaluation]
    C --> F[Adaptive Decision]
    C --> G[Report Generation]
    D --> H[LangChain Prompt Templates]
    E --> H
    G --> H
    H --> I[Groq API - GPT-OSS 120B]
    I --> J[Pydantic Validation]
    J --> C
    C <--> K[Interview State and Checkpoints]
    C --> B
    B --> L[Performance Dashboard]
```

---

## 🔄 Interview Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Initialize Interview State]
    B --> C[Generate Question]
    C --> D[Wait for Candidate Answer]
    D --> E[Evaluate Answer]
    E --> F[Update Interview History]
    F --> G[Adaptive Decision]
    G --> H{Interview Completed?}
    H -->|No| C
    H -->|Yes| I[Generate Final Report]
    I --> J[Display Performance Dashboard]
    J --> K([End])
```

The workflow uses LangGraph interrupts to pause execution while waiting for candidate input. Once an answer is submitted, the graph resumes execution using the Command API.

---

## 🧠 Adaptive Difficulty Algorithm

Evalora AI dynamically adjusts question difficulty using the candidate's latest answer score.

| Score Range | Decision |
|---|---|
| 0 to below 5 | Decrease difficulty |
| 5 to below 8 | Maintain difficulty |
| 8 to 10 | Increase difficulty |

Difficulty levels:

```text
Easy → Medium → Hard
```

The system maintains difficulty within these three levels and generates contextual follow-up questions when further assessment is required.

---

## 📊 Answer Evaluation

Each candidate response is evaluated across four parameters:

| Parameter | Maximum Score |
|---|---|
| Correctness | 10 |
| Relevance | 10 |
| Clarity | 10 |
| Technical Depth | 10 |

The answer score is calculated as:

```text
Answer Score = (Correctness + Relevance + Clarity + Technical Depth) / 4
```

The overall interview score is calculated as the average score across all completed questions.

---

## 📁 Project Structure

```text
Evalora-AI/
│
├── backend/
│   ├── __init__.py
│   ├── llm.py
│   ├── schemas.py
│   ├── state.py
│   ├── prompts.py
│   ├── nodes.py
│   └── graph.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   ├── __init__.py
│   ├── test_schemas.py
│   ├── test_state.py
│   ├── test_prompts.py
│   ├── test_nodes.py
│   └── test_graph.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Evalora-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```powershell
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Get your API key from the [Groq Console](https://console.groq.com/keys).

Never commit your actual API key or `.env` file to GitHub.

### 6. Run the application

```bash
python -m streamlit run frontend/app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 💻 How to Use

1. Select your target job role.
2. Enter the technical topic you want to practice.
3. Select the initial difficulty level.
4. Choose the number of interview questions.
5. Start the interview.
6. Submit answers to the generated questions.
7. Receive AI-powered evaluation and feedback.
8. Review your final performance dashboard.
9. Download your personalized interview report.

---

## 🧪 Testing

Run individual backend tests from the project root.

### State Management

```bash
python -m tests.test_state
```

### Structured LLM Outputs

```bash
python -m tests.test_schemas
```

### Prompt Templates

```bash
python -m tests.test_prompts
```

### Interview Nodes

```bash
python -m tests.test_nodes
```

### Complete LangGraph Workflow

```bash
python -m tests.test_graph
```

The schema, node, and graph integration tests require a configured Groq API key. The node and graph tests also require interactive candidate input.

---

## 🤖 GenAI Concepts Implemented

- Large Language Model Integration
- Prompt Engineering
- Structured Output Generation
- Stateful AI Workflow Orchestration
- Human-in-the-Loop
- Conditional Routing
- Context-Aware Question Generation
- Adaptive Decision-Making
- State Management
- Checkpointing
- LLM-Based Answer Evaluation

---

## 📌 Current Limitations

- Interview checkpoints are stored in memory and do not persist after an application restart.
- Answer evaluation depends on LLM accuracy and may occasionally produce inconsistent scores.
- The application requires an active internet connection and Groq API access.
- User authentication and permanent interview history storage are not currently implemented.

---

## 🔮 Future Enhancements

- Voice-based interviews using speech-to-text and text-to-speech.
- Resume-based personalized interview generation.
- Coding interviews with automated code evaluation.
- RAG-based interviews using domain-specific knowledge.
- User authentication and persistent interview history.
- PDF report generation.
- Long-term candidate performance tracking.
- Automated testing and CI/CD integration.
- Cloud deployment and scalable session management.

---

## 🎯 Use Cases

- Technical placement preparation
- AI and Machine Learning interview practice
- Software engineering mock interviews
- Personalized technical skill assessment
- Identification of technical knowledge gaps
- Interview performance improvement

---

## 👩‍💻 Author

**Prachi Chavan**

AI & Data Science | Generative AI | Machine Learning

---

## ⭐ Support

If you find this project useful, consider giving the repository a star.

**Evalora AI — Practice Smarter. Improve Continuously. Interview Confidently.**
