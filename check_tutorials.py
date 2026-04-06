# (same content as before)
import os
import re

def parse_tutorials(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Very crude extraction of languages and topics
    languages = ['c', 'java', 'cpp', 'python', 'javascript']
    for lang in languages:
        # Search for language block
        lang_match = re.search(fr"id:\s*['\"]{lang}['\"].*?topics:\s*\[(.*?)\n\s+\]\s+\n", content, re.DOTALL | re.IGNORECASE)
        # That regex is likely too simple. Let's just find topic blocks.
        print(f"--- Language: {lang} ---")
        lang_pos = content.find(f"id: '{lang}'")
        if lang_pos == -1: continue
        
        # Approximate topic count by looking for 'id:' inside the topics array
        # This is very rough.
        q_counts = re.findall(r"quiz:\s*\[(.*?)\],", content[lang_pos:lang_pos+100000], re.DOTALL)
        print(f"Found {len(q_counts)} quiz blocks")
        for i, q_content in enumerate(q_counts):
            q_count = len(re.findall(r"question:", q_content))
            print(f"  Topic {i+1} questions: {q_count}")

if __name__ == "__main__":
    parse_tutorials(r"d:\CSE 1005 LAB\coding-arena-main\frontend-react\src\data\tutorials.ts")
