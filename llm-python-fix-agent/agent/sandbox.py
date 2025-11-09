import docker

def run_in_sandbox(code: str) -> str:
    """
    Run Python code safely in a Docker container and return stdout or error.
    """
    client = docker.from_env()
    try:
        result = client.containers.run(
            image="python:3.10-slim",
            command=["python", "-c", code],
            remove=True,
            stdout=True,
            stderr=True
        )
        return result.decode("utf-8", errors="replace")
    except docker.errors.ContainerError as e:
        try:
            stderr_msg = e.stderr.decode("utf-8", errors="replace")
        except Exception:
            stderr_msg = str(e)
        return f"Runtime error:\n{stderr_msg}"
    except Exception as e:
        return f"Sandbox error: {str(e)}"
