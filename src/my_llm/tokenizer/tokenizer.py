import sys
from pathlib import Path
import re

file_path = Path(__file__).resolve().parent 
raw_text = ""
try :
    with open("./data/the_verdict.txt", "r", encoding="utf-8") as f:
        raw_text = f.read()
except FileNotFoundError as fnfE :
    sys.exit(f"Error finding the file: {fnfE}")
except NameError as nErr :
    sys.exit(f"Error handling text file: {nErr}")
except: 
    sys.exit("I dont know the error")

# with open(file_path/"data/the_verdict.txt", "r", encoding="utf-8") as f:
#         raw_text = f.read()

print("Total number of characters: ", len(raw_text))
print(raw_text[:99])

text = "Hello, world. This, is a test."

# result = re.split(r'(\s)', text) --> some words remain connected to punctuation characters
result = re.split(r'([,.]|\s)', text)
result = [item for item in result if item.strip()]
print(result)