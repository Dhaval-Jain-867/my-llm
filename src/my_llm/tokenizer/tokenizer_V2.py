import sys
from pathlib import Path
import re

def create_vocab(text) :
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    
    all_words = sorted(set(preprocessed))
    all_words.extend(["<|endoftext|>", "<|unk|>"]) # new line
    vocab = {word: index for index, word in enumerate(all_words)}
    return vocab

# tokenizer class consisting of encode and decode methods
class SimpleTokenizerV2:
    def __init__(self, vocab) :
        self.str_to_int = vocab
        self.int_to_str = {i:s for s, i in vocab.items()}

    def encode(self, text) :
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        preprocessed = [item.strip() for item in preprocessed if item.strip()]
        preprocessed = [item if item in self.str_to_int else "<|unk|>" for item in preprocessed] # new line
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self, ids) :
        t = [self.int_to_str[i] for i in ids]
        text = " ".join(t)
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
        return text

# fetching the file
file_path = Path(__file__).resolve().parent 
raw_text = ""
try :
    with open(file_path/"data/the_verdict.txt", "r", encoding="utf-8") as f:
        raw_text = f.read()
except FileNotFoundError as fnfE :
    sys.exit(f"Error finding the file: {fnfE}")
except NameError as nErr :
    sys.exit(f"Error handling text file: {nErr}")
except: 
    sys.exit("I dont know the error")

# creating vocabulary using the fetched file
verdict_vocab = create_vocab(raw_text)

# testing created vocab
tokenizer = SimpleTokenizerV2(verdict_vocab)
text = """"It's the last he painted, you know," 
       Mrs. Gisburn said with pardonable pride."""
ids = tokenizer.encode(text)
decoded_text = tokenizer.decode(ids)
print(ids)

text2 = "Hello, do you like tea?"
id2 = tokenizer.encode(text2)
decoded_text2 = tokenizer.decode(id2)
print(id2) # it throws an error because hello was not in verdict vocab
print(decoded_text2)