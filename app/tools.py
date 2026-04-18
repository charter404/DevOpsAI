import subprocess

# ✅ Allowed commands (SECURITY - VERY IMPORTANT)
ALLOWED_COMMANDS = [
    # Pods
    "kubectl get pods",
    "kubectl get pods -o wide",
    "kubectl describe pod",
    "kubectl logs",
    "kubectl logs --previous",
    "kubectl top pod",

    # Services
    "kubectl get svc",
    "kubectl describe svc",

    # Deployments
    "kubectl get deployments",
    "kubectl describe deployment",
    "kubectl rollout status",
    "kubectl rollout history",

    # Nodes
    "kubectl get nodes",
    "kubectl describe node",
    "kubectl top node",

    # Namespaces
    "kubectl get namespaces",

    # Events
    "kubectl get events",
    "kubectl get events --sort-by",

    # Configs
    "kubectl get configmap",
    "kubectl describe configmap",

    # Secrets
    "kubectl get secrets",
    "kubectl describe secret",

    # Networking
    "kubectl get endpoints",
    "kubectl describe endpoints",

    # ReplicaSets
    "kubectl get rs",
    "kubectl describe rs"
]
def is_command_allowed(command: str) -> bool:
    """
    Check if the command is allowed
    """
    return any(command.startswith(cmd) for cmd in ALLOWED_COMMANDS)


def run_kubectl(command: str) -> str:
    """
    Executes kubectl command safely and returns output
    """

    # 🔒 Security check
    if not is_command_allowed(command):
        return f"❌ Command not allowed: {command}"

    try:
        print(f"[INFO] Running: {command}")

        result = subprocess.check_output(
            command,
            shell=True,
            stderr=subprocess.STDOUT
        )

        output = result.decode("utf-8")

        # 🔥 Limit output size (VERY IMPORTANT for LLaMA)
        MAX_LENGTH = 4000
        if len(output) > MAX_LENGTH:
            output = output[-MAX_LENGTH:]

        return output

    except subprocess.CalledProcessError as e:
        return f"❌ Command failed:\n{e.output.decode('utf-8')}"
    except Exception as e:
        return f"❌ Error: {str(e)}"
