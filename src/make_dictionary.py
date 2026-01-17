import os
from nlpcore import WordCounter

from utils import process_batch

def main():
    src_folder_path = "../data/raw/html"
    dest_folder_path = "../data/raw/text"
    process_batch(src_folder_path, dest_folder_path, html_to_text, save_result_to_file)
    
    wordCounter = WordCounter()
    for filename in os.listdir(src_folder_path):
        file_path = os.path.join(src_folder_path, filename)
        if os.path.isfile(file_path):
            with open(file_path, "r") as f:
                for line in f:
                    #line = ''.join(char for char in line if ord(char) < 128)
                    line = ''.join(char for char in line if char.isalpha() or char.isspace() or char in ":.,")
                    line = line.lower()
                    line = line.replace(':',' : ')
                    line = line.replace('.',' . ')
                    line = line.replace(',',' , ')
                    line = ' '.join(line.split())

                    words = line.split()
                    if len(words) < 3: continue
                    for word in words:
                        wordCounter.add_word(word)
    #wordCounter.print()
    #wordCounter.print_with_min_count(10)
    wordCounter.save_to_file("word_count.txt")

if __name__ == "__main__":
    main()