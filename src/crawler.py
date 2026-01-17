import requests
from bs4 import BeautifulSoup


def save_text_to_file(text, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(text)

def main():
    url = "https://www.rosario3.com"  # Replace with your target URL
    response = requests.get(url)
    html_content = None
    if response.status_code == 200:
        html_content = response.text
        

    if html_content:
        soup = BeautifulSoup(html_content, 'html.parser')

        # Extract all text from the body of the page
        page_text = soup.get_text(separator='\n', strip=True)
        save_text_to_file(page_text, 'get_text.txt')

        # Or, extract text from specific elements (e.g., all paragraph tags)
        paragraphs = soup.find_all('p')
        pindex = 1
        for p in paragraphs:
            save_text_to_file(p.get_text(strip=True), f'paragraph_{pindex}.txt')
            pindex += 1

        # Or, extract text from elements with specific classes or IDs
        # For example, to get text from a div with class 'content'
        content_div = soup.find('div', class_='content')
        if content_div:
            save_text_to_file(content_div.get_text(strip=True), 'content_div.txt')

if __name__ == "__main__":
    main()
