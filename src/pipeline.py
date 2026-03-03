
                from langchain_openai import ChatOpenAI, AzureChatOpenAI
                from langchain.chains.combine_documents import create_stuff_documents_chain
                from langchain.prompts import PromptTemplate
                from src.retrievers.vectorstore import get_vectorstore
                from src.config import PROVIDER, CHAT_MODEL

                def _llm(temperature: float = 0.1):
                    if PROVIDER == "azure":
                        return AzureChatOpenAI(model=CHAT_MODEL, temperature=temperature)
                    return ChatOpenAI(model=CHAT_MODEL, temperature=temperature)

                def build_rag_chain():
                    vs = get_vectorstore()
                    retriever = vs.as_retriever(search_kwargs={"k": 6})
                    prompt = PromptTemplate(
                        input_variables=["context", "question"],
                        template=(
                            "You are DocuGenie. Use the context to answer. Cite sources as filenames.\n\n"
                            "Context: \n{context}\n\n"
                            "Question: \n{question}"
                        ),
                    )
                    llm = _llm()
                    chain = create_stuff_documents_chain(llm, prompt)
                    return chain, retriever
