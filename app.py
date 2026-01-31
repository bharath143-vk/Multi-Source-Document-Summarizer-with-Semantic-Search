from loaders.text_loader import load_text
from loaders.pdf_loader import pdf_loader
from chunking.text_splitters import split_docs
from embeddings.embedding_model import load_embeddings
from rag.pipeline import ANSWER_PROMPT,format_docs
from rag.retriever import build_vectorstore
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# text_docs=load_text("Virat Kohli is known for aggressive captaincy.")
# pdf_docs=pdf_loader('D:/GEN AI Langchain/MultiSourceRAG/demo files/dl-curriculum.pdf')

# combine text+pdf
# all_docs=text_docs+pdf_docs

def summarize_from_input(text,pdf_path,question):
    all_docs=[]
    if text:
        all_docs.extend(load_text(text))
    if pdf_path:
        all_docs.extend(pdf_loader(pdf_path))


    #splitting
    chunks=split_docs(all_docs)

    #embedding model
    embedding=load_embeddings()

    #building vector store
    vector_store=build_vectorstore(chunks,embedding)

    retriever=vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k":2}
    )


    docs=retriever.invoke(question)
    context=format_docs(docs)



    llm=ChatGroq(model="llama-3.1-8b-instant")

    chain=ANSWER_PROMPT|llm

    answer=chain.invoke({"question":question,"context":context})

    return answer.content

# text="""
# Linear Regression is a supervised machine learning algorithm used to predict continuous values by modeling the relationship between input features and an output variable. It assumes that this relationship is linear and represents it using a straight-line equation, typically written as *y = mx + b*. The main objective of linear regression is to find the best-fitting line that minimizes the error between predicted and actual values, usually measured using Mean Squared Error (MSE). The model learns its parameters, called weights and bias, by optimizing a cost function. Linear regression is simple, fast to train, and highly interpretable, which makes it easy to understand how each feature affects the prediction. It performs well when the data follows a linear pattern and contains minimal noise. Because of its simplicity and effectiveness, linear regression is widely used in fields like finance, economics, and real-world prediction problems such as house price estimation.
# """
# question="What are the important points mentioned about linear regression?"

# print(summarize_from_input(text,"",question))


