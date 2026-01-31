from langchain_core.prompts import PromptTemplate

ANSWER_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
Carefully read the context.
Answer the question using ONLY the information from the context.
You may summarize or reformat the information if needed.
If the answer cannot be derived from the context, say "I don't know".

Context:
{context}

Question:
{question}

Answer:
"""
)


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)