from openai import OpenAI
import os
from dotenv import load_dotenv
from opentelemetry import trace
 
load_dotenv("app/.env")
 
# Correct tracer
tracer = trace.get_tracer(__name__)
 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
 
 
def call_llm_with_trace(prompt: str, project_id: int):
    with tracer.start_as_current_span("llm-call") as span:
        try:
            span.set_attribute("project.id", project_id)
            span.set_attribute("input", prompt)
 
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful AI."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
 
            result = response.choices[0].message.content
 
            span.set_attribute("output", result)
 
            if hasattr(response, "usage") and response.usage:
                span.set_attribute("usage.prompt_tokens", response.usage.prompt_tokens)
                span.set_attribute("usage.completion_tokens", response.usage.completion_tokens)
                span.set_attribute("usage.total_tokens", response.usage.total_tokens)
 
            return result
 
        except Exception as e:
            span.record_exception(e)
            span.set_attribute("error", True)
            span.set_attribute("error.message", str(e))
            raise
 