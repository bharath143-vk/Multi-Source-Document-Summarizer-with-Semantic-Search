from langchain_community.document_loaders import PyPDFLoader

def pdf_loader(pdf_path:str):
    loader=PyPDFLoader(pdf_path)
    return loader.load()
