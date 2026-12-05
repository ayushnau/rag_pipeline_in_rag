import uuid
import re

def get_chunk(content):
    chunks = []
    ids = []
    
    # Split content by markdown headers (#, ##, ###, etc.)
    # We use a regex to find lines starting with 1-6 hashtags
    header_regex = re.compile(r'^(#{1,6})\s+(.+)$', re.MULTILINE)
    
    matches = list(header_regex.finditer(content))
    
    # If no headers found, just chunk by paragraphs as a fallback
    if not matches:
        for chunk in content.split('\n\n'):
            if chunk.strip():
                chunks.append(chunk.strip())
                ids.append(str(uuid.uuid4()))
        return chunks, ids

    # Heading stack keeps track of where we are in the hierarchy
    heading_stack = []
    
    # Handle text before the first heading (if any)
    first_match_start = matches[0].start()
    intro_text = content[:first_match_start].strip()
    if intro_text:
        chunks.append(intro_text)
        ids.append(str(uuid.uuid4()))

    # Iterate through each header and the content that follows it
    for i, match in enumerate(matches):
        level = len(match.group(1)) # Number of '#' characters
        heading_text = match.group(2).strip()
        
        # Get the content from the end of this header to the start of the next
        start_pos = match.end()
        end_pos = matches[i+1].start() if i + 1 < len(matches) else len(content)
        section_content = content[start_pos:end_pos].strip()
        
        # Update our heading stack
        # If we are at level 2, we clear out anything at level 2 or deeper
        heading_stack = heading_stack[:level - 1]
        heading_stack.append(heading_text)
        
        # Build the header path: "Ayush Nautiyal > Professional Experience > Petpooja"
        header_path = " > ".join(heading_stack)
        
        # Combine the path with the content
        full_chunk_text = f"Section: {header_path}\n\n{section_content}"
        
        # Optional: If a chunk is completely empty, skip it
        if section_content:
            chunks.append(full_chunk_text)
            ids.append(str(uuid.uuid4()))
            
    return chunks, ids