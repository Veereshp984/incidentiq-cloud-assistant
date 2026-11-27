from app.services.llm_service import generate_response

prompt = """
Explain Kubernetes CrashLoopBackOff in simple terms.
Give three common causes.
"""


response = generate_response(prompt)

print(response)