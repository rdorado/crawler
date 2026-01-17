import sys
import argparse
from bs4 import BeautifulSoup

from utils import process_batch, save_result_to_file

def html_to_text(file_path):
    page_text = ""
    with open(file_path, "r") as f:
        content = f.read()
        soup = BeautifulSoup(content, 'html.parser')
        page_text = soup.get_text(separator='\n', strip=True)
    return page_text


def main(args):
    parser = argparse.ArgumentParser()
    parser.parse_args()
    parser.add_argument("echo", help="echo the string you use here")
    args = parser.parse_args()
    print(args.echo)

    #src_folder_path = "../data/raw/html"
    #dest_folder_path = "../data/raw/text"
    #process_batch(src_folder_path, dest_folder_path, html_to_text, save_result_to_file)


if __name__ == "__main__":
    main(sys.argv[1:])