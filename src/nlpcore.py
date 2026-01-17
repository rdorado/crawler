class WordCounter:

    tags = sorted([
        ',', '.', ':', 'a', 'ante', 'bajo', 'cabe', 'con', 'contra',
        'de', 'del', 'desde', 'durante', 'en', 'entre',
        'al', 
        'hacia', 'hasta', 'mediante', 'para', 'por',
        'según', 'sin', 'so', 'sobre', 'tras',
        'la', 'las', 'le', 'les', 'lo', 'el', 'los',
        'me', 'mi', 'mis', 'no', 'nos', 'nosotras', 'nosotros',
        'o', 'os', 'para', 'por', 'que', 'se', 'según', 'sin', 'so', 'sobre', 'su', 'sus', 'te', 'tras', 'tu', 'tus',
        'u', 'un', 'una', 'unas', 'unos', 'versus', 'vía', 'y',
        'yo', 'tú', 'él', 'ella', 'ellas', 'ellos', 'esa', 'esas', 'ese', 'esos', 'esta', 'estas', 'este', 'estos',
        'aquella', 'aquellas', 'aquel', 'aquellos', 'vosotras', 'vosotros'
    ])

    def __init__(self):
        self.counts = {}

    def add_word(self, word):
        self.counts[word] = self.counts.get(word, 0) + 1

    def add_words(self, words):
        for word in words:
            self.add_word(word)

    def get_count(self, word):
        return self.counts.get(word, 0)

    def most_common(self, n=10):
        return sorted(self.counts.items(), key=lambda x: x[1], reverse=True)[:n]

    def print(self):
        for word, count in self.counts.items():
            print(f"{word}: {count}")

    def save_to_file(self, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            for word, count in sorted(self.counts.items(), key=lambda x: x[0], reverse=False):
                f.write(f"{word}\t{count}\n")

    def read_from_file(self, filename):
        self.counts.clear()
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                word, count = line.strip().split('\t')
                self.counts[word] = int(count)

    def print_with_min_count(self, min_count):
        for word, count in self.counts.items():
            if count >= min_count and word not in self.tags:
                print(f"{word}: {count}")