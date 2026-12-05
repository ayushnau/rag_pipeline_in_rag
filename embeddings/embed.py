
from .embedder import create_embeddings
from .load_file import get_file_content
from .get_chunks import get_chunk

from database.connection import SessionLocal
from database.models import ChunkModel
from sqlalchemy import delete



FILE_PATH = './ayush_nautiyal_resume.md'

if __name__ == "__main__":
	content = get_file_content(FILE_PATH)
	text_chunks, ids = get_chunk(content);



# now i have chunks , i want to get the embeddings with the embed model and save to db using postgres model. 

	embeddings_list = [];
	for chunk in text_chunks:
		embeddings = create_embeddings(chunk);
		embeddings_list.append(embeddings);


		# print(embeddings)

	chunks = [{"id": ids[idx], "text": chunk, "source": FILE_PATH, "embedding": embeddings_list[idx]} for idx, chunk in enumerate(text_chunks)]


	# pprint(chunks[0]);




	db = SessionLocal();

	try:
		db.execute(delete(ChunkModel))
		for chunk in chunks:
			db_chunk = ChunkModel(
					**chunk
				)
			db.add(db_chunk);
		db.commit()
	finally:
		db.close()







# streaming verion of above save 
# def stream_chunks_and_save(chunks_iterator, batch_size=100):
#     db = SessionLocal()
#     buffer = []
#     try:
#         for chunk in chunks_iterator:                 # generator, not list
#             chunk.embeddings = embed(chunk.text)      # embed one at a time
#             buffer.append(chunk)

#             if len(buffer) >= batch_size:
#                 db.bulk_insert_mappings(
#                     ChunkModel,
#                     [
#                         {"id": c.id, "text": c.text,
#                          "source": c.source, "embedding": c.embeddings}
#                         for c in buffer
#                     ],
#                 )
#                 db.commit()
#                 db.expunge_all()
#                 buffer.clear()                        # free memory

#         # flush the tail
#         if buffer:
#             db.bulk_insert_mappings(
#                 ChunkModel,
#                 [{"id": c.id, "text": c.text,
#                   "source": c.source, "embedding": c.embeddings}
#                  for c in buffer],
#             )
#             db.commit()

#     except Exception:
#         db.rollback()
#         raise
#     finally:
#         db.close()













