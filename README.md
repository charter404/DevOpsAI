# 🚀 AI DevOps Assistant using LLaMA + Kubernetes + Logs

A production-style **local AI-powered DevOps assistant** that helps analyze Kubernetes workloads using a locally running LLM.

This project combines:

* **LLaMA (via Ollama)** for reasoning
* **Python** for orchestration and logic
* **kubectl** for real-time cluster inspection
* **Intent detection + agent workflow** for accurate responses

---

# 📌 Project Overview

This project acts like an **AI SRE / DevOps assistant**.

You can ask questions such as:

* How many pods are running?
* Which pods are running?
* What issue is there in nginx pod?
* How many services are available?
* Show node status
* Check deployment rollout

The assistant automatically:

1. Understands the question
2. Detects user intent
3. Chooses the right `kubectl` command
4. Executes it safely
5. Uses LLaMA to reason on the output
6. Returns an easy-to-understand answer

---

# 🧠 High-Level Workflow

```text
User Query
   ↓
main.py
   ↓
agent.py
   ↓
Intent Detection
   ↓
LLaMA decides TOOL command
   ↓
tools.py runs kubectl
   ↓
Output returned
   ↓
Python logic / LLaMA reasoning
   ↓
Final answer to user
```

---

# 🏗️ Project Structure

```text
testbot1/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── agent.py
│   ├── tools.py
│   └── llama_client.py
│
├── venvllama/
├── README.md
└── requirements.txt
```

---

# 📂 File-by-File Explanation

---

## 1️⃣ `main.py`

This is the **entry point** of the project.

It keeps the chatbot running in loop mode.

### Responsibilities

* Starts the assistant
* Takes user input
* Sends query to `agent.py`
* Prints final response

### Flow

```text
Start program
   ↓
Take question from user
   ↓
Send to agent_loop()
   ↓
Print response
   ↓
Wait for next question
```

---

## 2️⃣ `agent.py`

This is the **brain of the application**.

It handles:

* intent detection
* LLM prompt generation
* command extraction
* response processing
* structured output

This is where the **AI agent logic** lives.

### Responsibilities

### ✅ Intent Detection

Examples:

```text
"how many pods"
→ count
```

```text
"which pods"
→ list
```

```text
"issue in nginx pod"
→ debug
```

---

### ✅ Tool Invocation

It asks LLaMA to generate:

```text
TOOL: kubectl get pods
```

Then extracts and runs it.

---

### ✅ Logic Layer

Certain tasks are handled in Python for accuracy.

Example:

```text
count pods
```

This is handled in Python instead of AI to avoid hallucination.

---

## 3️⃣ `tools.py`

This file safely runs Kubernetes commands.

It acts as the **tool execution layer**.

### Responsibilities

* validate commands
* allow only safe commands
* run `kubectl`
* return output

---

### 🔐 Security Layer

Only read-only commands are allowed.

Examples:

```text
kubectl get pods
kubectl logs
kubectl describe pod
```

Blocked examples:

```text
kubectl delete
kubectl apply
kubectl exec
```

This keeps the system safe.

---

## 4️⃣ `llama_client.py`

This file communicates with **Ollama API**.

It sends prompt requests to the local LLaMA model.

### Flow

```text
Python prompt
   ↓
Ollama API
   ↓
LLaMA model
   ↓
AI response
```

---

# ⚙️ End-to-End Workflow Example

---

## Example Query

```text
How many pods are running?
```

---

## Step 1 → User enters query

```text
main.py
```

captures:

```text
How many pods are running?
```

---

## Step 2 → Sent to `agent.py`

Intent detected:

```text
count
```

---

## Step 3 → Prompt sent to LLaMA

```text
You are a DevOps AI agent.
Use tool.
```

LLaMA returns:

```text
TOOL: kubectl get pods
```

---

## Step 4 → `tools.py`

Runs:

```bash
kubectl get pods
```

Example output:

```text
NAME           READY   STATUS
nginx          1/1     Running
guestbook-ui   1/1     Running
```

---

## Step 5 → Python logic

Counts rows:

```text
2 pods
```

---

## Step 6 → Final response

```text
FINAL: 2 pods are running
```

---

# 🔥 Why Hybrid AI Design?

This project uses **Hybrid AI Architecture**.

Instead of relying only on LLaMA:

```text
AI + deterministic Python logic
```

---

## Python handles

* counting
* parsing
* command safety
* exact numbers

---

## LLaMA handles

* reasoning
* debugging
* explanation
* next steps

This avoids hallucination.

---

# 🛠️ Setup Instructions (Mac Sequoia)

---

## 1. Install Ollama

```bash
brew install ollama
```

---

## 2. Start Ollama

```bash
ollama serve
```

---

## 3. Pull model

```bash
ollama run llama3:8b
```

---

## 4. Create virtual environment

```bash
python3 -m venv venvllama
source venvllama/bin/activate
```

---

## 5. Install requirements

```bash
pip install requests
```

---

## 6. Run project

```bash
python -m app.main
```

---

# 💬 Example Supported Queries

```text
How many pods are running?
```

```text
Which services are available?
```

```text
Show node status
```

```text
Issue in nginx pod
```

```text
Check deployment rollout
```

---

# 🔐 Safety Features

This project is intentionally **read-only**.

Allowed:

```text
get
logs
describe
top
rollout status
```

Not allowed:

```text
delete
edit
apply
scale
exec
```

---

# 🚀 Future Enhancements

Planned upgrades:

* Slack bot integration
* Prometheus alert integration
* auto-remediation workflows
* multi-step debugging
* memory/context retention
* web dashboard

---

# 💼 Resume / Interview Value

This is a strong real-world project for:

* DevOps Engineer
* SRE
* Platform Engineer
* AI Infra Engineer
* MLOps Engineer

---

# 💥 Resume One-Liner

Built a hybrid AI-powered DevOps assistant using LLaMA, Python, and Kubernetes that performs intelligent cluster diagnostics through secure read-only kubectl tool execution.

---

# 👨‍💻 Author

Nirbhay Kumar

AI + DevOps + Kubernetes + LLM Engineering Project

