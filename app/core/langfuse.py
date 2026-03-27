from langfuse import Langfuse
import os
import base64
from dotenv import load_dotenv
 
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
 
load_dotenv("app/.env")
 
# Load keys
public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
secret_key = os.getenv("LANGFUSE_SECRET_KEY")
 
# Init Langfuse
langfuse = Langfuse(
    public_key=public_key,
    secret_key=secret_key,
    host="https://cloud.langfuse.com"
)
 
# ✅ FIX: Create Basic Auth manually
auth_string = f"{public_key}:{secret_key}"
auth_base64 = base64.b64encode(auth_string.encode()).decode()
 
# ✅ Setup OpenTelemetry
trace.set_tracer_provider(TracerProvider())
 
otlp_exporter = OTLPSpanExporter(
    endpoint="https://cloud.langfuse.com/api/public/otel/v1/traces",
    headers={
        "Authorization": f"Basic {auth_base64}"
    }
)
 
span_processor = BatchSpanProcessor(otlp_exporter)
trace.get_tracer_provider().add_span_processor(span_processor)
 