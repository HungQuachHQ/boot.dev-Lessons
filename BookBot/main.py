import sys
from stats import get_num_words
from stats import count_characters
from stats import chars_dict_to_sorted_list

def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        file_contents = f.read()
    
    return file_contents

def print_report(book_path: str, word_count: int, sorted_list: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for character, count in sorted_list:
        if character.isalpha() == True:
            print(f"{character}: {count}")
        else:
            continue

    print("============= END ===============")

def main():
    if len(sys.argv) < 2: 
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path: str = sys.argv[1]
    contents: str = get_book_text(book_path)
    num_words: int = get_num_words(contents)
    character_dictionary: dict[str, int] = count_characters(contents)
    sorted_character_dictionary: list[tuple[str, int]] = chars_dict_to_sorted_list(character_dictionary)

    print_report(book_path, num_words, sorted_character_dictionary)

main()