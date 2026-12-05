# 1. inoke with the terminal and pass the string. 
# 2. create the embeddings for the passed string query 
# 3. create seprate search file with serach vector + exact search results to db and then get the matching patterns with rrf. 
# 4. return the result to llm model and then let it answer it. 





# 1. create the folder for the search results seprate.  (do same for embedding)
# 2. call the embedder for the text query and get it. 
# 3. find how to create the query for the embeddings i have vs what is in db. 
# 4. do same for the exact term serach 
# 5. merge them with rrf 
# 6. while doing so check can we also maintain the pydntic here or what changes we will need to make in sqlalchemey



import sys;
from models.models import Query
from agent.agent import run_cli_agent


# query_model = Query(text=sys.argv[1]);
# results = search_query(query_model.text);	
results = run_cli_agent()
print(results)





