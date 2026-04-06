
import os

tutorials_ts_path = r'd:\CSE 1005 LAB\coding-arena-main\frontend-react\src\data\tutorials.ts'
extracted_data_path = r'C:\Users\Prakesh\.gemini\antigravity\brain\222227e8-964a-4db5-9596-aa0d58049867\extracted_data.txt'

# Read current tutorials.ts (contains interfaces and C tutorial)
with open(tutorials_ts_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the end of the C tutorial array entry
# The file ends with:
#   }
# ];
# We want to change it to:
#   },
# (Java data...)
# ];

# Let's find the second to last line which should be the closing brace of the C tutorial object
# Line 92 in the view_file was "  }"
for i in range(len(lines) - 1, -1, -1):
    if lines[i].strip() == '}':
        lines[i] = '  },\n'
        break

# Remove any lines containing only ]; (the array closer)
filtered_lines = [line for line in lines if line.strip() != '];']

# Read extracted_data.txt
with open(extracted_data_path, 'r', encoding='utf-8') as f:
    extracted_lines = f.readlines()

# Fix the first line of extracted_data.txt
# extracted_data.txt starts with: "      }id: 'java',"
# We want it to start with: "  {"
extracted_lines[0] = "  {\n    id: 'java',\n"

# Remove the last line from extracted_lines if it is ];
if extracted_lines[-1].strip() == '];':
    extracted_lines = extracted_lines[:-1]

# Combine everything
final_content = "".join(filtered_lines) + "".join(extracted_lines) + "];\n"

# Write back to tutorials.ts
with open(tutorials_ts_path, 'w', encoding='utf-8') as f:
    f.write(final_content)

print("tutorials.ts restored successfully.")
