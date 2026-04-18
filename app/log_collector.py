import subprocess

def get_pod_logs(pod_name, namespace="default"):
    try:
        cmd = f"kubectl logs {pod_name} -n {namespace}"
        logs = subprocess.check_output(cmd, shell=True).decode()
        return logs
    except Exception as e:
        return f"Error fetching logs: {str(e)}"
