from langchain_core.documents import Document

def load_text(text:str,source="user_text"):
    return [Document(page_content=text,metadata={"source":source})]