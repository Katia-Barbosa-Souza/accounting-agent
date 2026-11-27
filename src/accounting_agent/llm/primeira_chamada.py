from langchain_core.prompts import ChatPromptTemplate

from accounting_agent.llm.client import get_llm

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Você é um contador."),
        ("human", "Classifique: {descricao}"),
    ]
)
chain = prompt | get_llm()

resposta = chain.invoke({"descricao": "papel e toner, R$ 480"})
print(resposta.content)