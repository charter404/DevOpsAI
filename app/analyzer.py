from app.llama_client import query_llama

def analyze_logs(logs):
    prompt = f"""
You are a senior DevOps engineer.

Analyze the logs and provide:
1. Root cause
2. Fix (with kubectl command if possible)
3. Severity (Low/Medium/High)

Logs:
{logs}
"""
    return query_llama(prompt)
