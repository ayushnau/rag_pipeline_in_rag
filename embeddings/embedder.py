

# I have to save the chunks in db which will later be searched against based on the quesiton embeddings. 


# doc
# id
# text





# chunk

# id
# text 
# source 
# embeddings 
# tsv 




# pass the chunks and save batch of 5 to db. 
# create the function which takes the chunk and save it to db. 
# embeddings i think we will get from llama 
# for tsv i will need to check directly. with postgres . 


import ollama
from pprint import pprint



def create_embeddings(input):
	response = ollama.embed(
		model = "nomic-embed-text",
		input = input
		)

	return response.embeddings[0]
