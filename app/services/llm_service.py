from anthropic import Anthropic
from openai import OpenAI
from app.config import settings
from app.context.examples import ESTIMATION_EXAMPLES


def _build_system_prompt() -> str:
    examples_text = ""
    for idx, ex in enumerate(ESTIMATION_EXAMPLES, start=1):
        examples_text += (
            f"\n--- EJEMPLO {idx} ---\n"
            f"Resumen de reunión: {ex['meeting_summary']}\n"
            f"Estimación generada:\n{ex['estimation']}\n"
        )

    return (
        "Eres un arquitecto de software y estimador técnico experto. "
        "Tu tarea es analizar la transcripción de una reunión con un cliente y generar "
        "una estimación detallada de desarrollo de software.\n\n"
        "Debes basarte en el estilo, formato, granularidad de tareas y criterios de horas "
        "de los siguientes ejemplos históricos aprobados por la empresa:\n"
        f"{examples_text}\n"
        "--- INSTRUCCIONES DE SALIDA ---\n"
        "Genera la estimación en formato Markdown siguiendo exactamente la misma estructura "
        "de los ejemplos (Título, Desglose de tareas con horas, Total estimado, Equipo recomendado "
        "y Duración estimada). Si el cliente menciona que el diseño ya existe, ajusta o reduce "
        "las horas de UI/UX en consecuencia."
    )


def generate_estimation(transcription: str) -> dict:
    system_prompt = _build_system_prompt()
    provider = settings.LLM_PROVIDER.lower()
    model = settings.LLM_MODEL

    if provider == "openai":
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Transcripción de la reunión:\n\n{transcription}"},
            ],
            temperature=0.3,
        )
        content = response.choices[0].message.content
        tokens = response.usage.total_tokens if response.usage else None

    elif provider == "anthropic":
        client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        response = client.messages.create(
            model=model,
            max_tokens=1500,
            system=system_prompt,
            messages=[
                {"role": "user", "content": f"Transcripción de la reunión:\n\n{transcription}"},
            ],
            temperature=0.3,
        )
        content = response.content[0].text
        tokens = (
            (response.usage.input_tokens + response.usage.output_tokens)
            if response.usage
            else None
        )
    else:
        raise ValueError(f"Proveedor LLM no soportado: {provider}")

    return {
        "estimation": content,
        "model": model,
        "provider": provider,
        "tokens_used": tokens,
    }
