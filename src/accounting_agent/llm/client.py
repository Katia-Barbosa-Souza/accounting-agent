from langchain_groq import ChatGroq

from accounting_agent.config import get_settings


def get_llm(temperature: float = 0.0) -> ChatGroq:
    s = get_settings()
    if s.llm_provider != "groq":
        raise NotImplementedError(f"Provedor ainda não suportado: {s.llm_provider}")
    if not s.llm_api_key:
        raise RuntimeError("LLM_API_KEY vazia. Preencha o arquivo .env.")
    return ChatGroq(
        model=s.llm_model,
        api_key=s.llm_api_key,
        temperature=temperature,
        max_tokens=1500,
    )