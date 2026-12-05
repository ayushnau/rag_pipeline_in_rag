import chromadb
from pprint import pprint
import uuid


client = chromadb.Client();

collection = client.get_or_create_collection('my-collection');


# import a file

file_path = "./ayush_nautiyal_resume.md"
with open(file_path, 'r', encoding='utf-8')  as f:
	text = f.read()

chunks = []
ids = []
for chunk in text.split('\n\n'):
	if(chunk.strip() != ''):
		chunks.append(chunk)
		ids.append(str(uuid.uuid4()))


# print(chunks)
# print(ids)

collection.add(
	documents= chunks,
	ids=ids
)


results = collection.query(
	query_texts=["who is aysh"],
	n_results = 2
	)


def callResults():
	currResults = collection.query(
	query_texts=["who is aysh"],
	n_results = 2
	)
	print(currResults);


# pprint(type(results));
# pprint(results);
# pprint(type(results.get('documents')));
# pprint(results.get('documents')[0][0])