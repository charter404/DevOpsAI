import re
from app.llama_client import query_llama
from app.tools import run_kubectl


def count_resources(output: str) -> int:
    lines = output.strip().split("\n")
    if len(lines) <= 1:
        return 0
    return len(lines) - 1


def detect_intent(query: str) -> str:
    query = query.lower()

    if "how many" in query or "count" in query:
        return "count"

    if "name" in query or "which" in query or "list" in query:
        return "list"

    if "issue" in query or "error" in query or "problem" in query:
        return "debug"

    return "general"


def extract_pod_names(output: str):
    lines = output.strip().split("\n")
    pods = [line.split()[0] for line in lines[1:] if line]
    return pods


def agent_loop(user_query: str) -> str:
    intent = detect_intent(user_query)

    prompt = f"""
You are a strict DevOps AI agent.

RULES:
- DO NOT guess
- ALWAYS use tools for Kubernetes queries
- Understand user intent before choosing command

INTENTS:
- Count → how many → kubectl get pods
- List → names / which → kubectl get pods
- Debug → issue/error → use describe or logs

OUTPUT FORMAT (STRICT):
TOOL: <command>

User query:
{user_query}
"""

    response = query_llama(prompt)
    print("LLAMA:", response)

    # ✅ Handle both formats
    match = re.search(r"(TOOL:|TO RUN COMMAND:)\s*(.*)", response)

    if match:
        command = match.group(2).strip()

        print(f"\n⚙️ Executing: {command}\n")

        tool_output = run_kubectl(command)

        # 🔥 Handle PODS smartly
        if "kubectl get pods" in command:
            if intent == "count":
                count = count_resources(tool_output)
                return f"FINAL: {count} pods are running"

            elif intent == "list":
                pods = extract_pod_names(tool_output)
                return f"FINAL: Running pods: {', '.join(pods)}"

            elif intent == "debug":
                # Let LLaMA analyze deeper
                final_prompt = f"""
You are a DevOps expert.

User query:
{user_query}

Pod list:
{tool_output}

Suggest what to check next (logs, describe, etc).

Respond:
FINAL: <next debugging step>
"""
                return query_llama(final_prompt)

        # 🔥 Handle SERVICES
        if "kubectl get svc" in command:
            if intent == "count":
                count = count_resources(tool_output)
                return f"FINAL: {count} services are running"

            elif intent == "list":
                lines = tool_output.strip().split("\n")
                services = [line.split()[0] for line in lines[1:] if line]
                return f"FINAL: Services: {', '.join(services)}"

        # 🔁 General fallback to LLaMA
        final_prompt = f"""
You are a precise DevOps assistant.

User query:
{user_query}

Command executed:
{command}

Command output:
{tool_output}

STRICT RULES:
- DO NOT hallucinate
- DO NOT add extra analysis
- Answer ONLY what user asked
- Keep answer short

FORMAT:
FINAL: <answer>
"""

        final_response = query_llama(final_prompt)

        final_match = re.search(r"FINAL:\s*(.*)", final_response, re.DOTALL)
        if final_match:
            return f"FINAL: {final_match.group(1).strip()}"

        return final_response

    # ❌ If LLaMA didn't return TOOL
    return "FINAL: Unable to determine action. Please rephrase your query."
