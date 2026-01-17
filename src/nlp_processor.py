import os
from nlpcore import WordCounter

from utils import process_batch, save_result_to_file


def preprocess_text(file_path):
    result = ""
    with open(file_path, "r") as f:
        for line in f:
            line = ''.join(char for char in line if char.isalpha() or char.isspace() or char in ":.,")
            line = line.lower()
            line = line.replace(':',' : ')
            line = line.replace('.',' . ')
            line = line.replace(',',' , ')
            line = ' '.join(line.split())
            result += line + "\n"
    return result
    
def main():
    src_folder_path = "../data/raw/text"
    dest_folder_path = "../data/preprocessed"
    process_batch(src_folder_path, dest_folder_path, preprocess_text, save_result_to_file)

if __name__ == "__main__":
    main()