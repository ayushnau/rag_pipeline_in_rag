from .vector import vector_search
from .keyword_search import keyword_search
from embeddings.embedder import create_embeddings
import ollama


def search_knowledge_base(query):
    embeddings = create_embeddings(query);
    vector_search_results = vector_search(embeddings, 5);
    keyword_results = keyword_search(query, 5)
    fused_results = reciprocal_rank_fusion(vector_search_results, keyword_results)
    context_text = "\n\n---\n\n".join([chunk.text for chunk, score in fused_results])

    if not context_text:
        return "No relevant information found in the knowledge base."
        
    return context_text




def reciprocal_rank_fusion(vector_results, keyword_results, k=60):
    """
    Combines two ranked lists of (ChunkModel, score) using RRF.
    """
    fused_scores = {}

    # 1. Process Vector Search Results
    # enumerate(..., start=1) gives us rank 1, 2, 3...
    for rank, (chunk, distance) in enumerate(vector_results, start=1):
        if chunk.id not in fused_scores:
            fused_scores[chunk.id] = {"chunk": chunk, "rrf_score": 0.0}
        
        fused_scores[chunk.id]["rrf_score"] += 1.0 / (k + rank)

    # 2. Process Keyword Search Results
    for rank, (chunk, ts_rank) in enumerate(keyword_results, start=1):
        if chunk.id not in fused_scores:
            fused_scores[chunk.id] = {"chunk": chunk, "rrf_score": 0.0}
            
        fused_scores[chunk.id]["rrf_score"] += 1.0 / (k + rank)

    # 3. Sort by the new fused score (Descending: highest score first)
    sorted_results = sorted(
        fused_scores.values(), 
        key=lambda x: x["rrf_score"], 
        reverse=True
    )
    # print(sorted_results[0]['chunk'].text);
    # Return a list of tuples just like your other search functions: (chunk, rrf_score)
    return [(item["chunk"], item["rrf_score"]) for item in sorted_results]





def generate_answer(query, results, llm="llama"):
    if llm == "llama":
        # 1. Extract text
        context_text = "\n\n---\n\n".join([chunk.text for chunk, distance in results])
        
        # 2. Build prompt (Separate the rules from the data)
        system_prompt = """You are a helpful assistant. Answer the user's question using ONLY the provided context. 
If the answer is not in the context, say "I don't have enough information to answer that."."""

        user_prompt = f"""
        Context:
        {context_text}
        
        Question: {query}
        """
        print(context_text)
        
        # 3. Call Ollama
        response = ollama.chat(
            model="llama3.2",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
        )
        
        return response  # Return just the string!

    return "LLM not supported"