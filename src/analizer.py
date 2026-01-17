from nlpcore import WordCounter

def main():
    wordCounter = WordCounter()
    wordCounter.read_from_file("word_count.txt")
    #wordCounter.save_to_file("word_count.txt")
    wordCounter.print_with_min_count(50)

if __name__ == "__main__":
    main()