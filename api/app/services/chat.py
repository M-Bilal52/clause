# from langchain.chat_models import init_chat_model
# from langchain_qdrant import QdrantVectorStore, RetrievalMode, FastEmbedSparse
# from pydantic import BaseModel

# from app.core.config import get_settings, get_embeddings, get_qdrant_client

# class Source(BaseModel):
#     source: str
#     page: int | None = None
#     score: float

# class Answer(BaseModel):
#     answer: str
#     sources: list[Source]

# class RAGService:
#     def __init__(self) -> None:
#         self.settings = get_settings()
#         # self.client = get_qdrant_client(self.settings)

#         # if not self.client.collection_exists(collection_name=self.settings.collection_name):
#         #     raise RuntimeError(f"Collection {self.settings.collection_name} does not exist. Please run the ingestion process first.")
#         # self.store = QdrantVectorStore(
#         #     client=self.client,
#         #     collection_name=self.settings.collection_name,
#         #     embedding=get_embeddings(self.settings),
#         #     sparse_embedding=FastEmbedSparse(model_name="Qdrant/bm25"),
#         #     retrieval_mode=RetrievalMode.HYBRID,
#         #     vector_name="dense",
#         #     sparse_vector_name="sparse"
#         # )

#         # self.llm = init_chat_model(
#              model=self.settings.chat_model,
#             model_provider=self.settings.chat_provider,
#             api_key=self.settings.chat_api_key,
#             #temperature=self.settings.temperature #for gemini models
#         )

#     def ask(self, question: str) -> None:
#         question = question.strip()
#         if not question:
#             raise ValueError("Question cannot be empty.")
#         results = self.store.similarity_search_with_score(query=question, k=self.settings.top_k)

#         if not results:
#             return Answer(answer="I don't know", sources=[])

#         context ="\n\n".join(doc.page_content for doc, score in results)

#         messages = [
#             {"role": "system", "content": self.settings.system},
#             {"role": "user", "content": f"Context:{context}\n\nQuestion: {question}"}
#         ]
#         return Answer(
#             answer=self.llm.invoke(input=messages).text,
#             sources=[
#                 Source(
#                     source=doc.metadata.get("source", "Unknown"),
#                     page=doc.metadata.get("page"),
#                     score=round(number=score, ndigits=4)
#                 )
#                 for doc, score in results
#             ]
#         )

#     def close(self) -> None:
#         self.client.close()
