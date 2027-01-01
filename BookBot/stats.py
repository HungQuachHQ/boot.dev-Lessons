def get_num_words(book_text: str) -> int:
    words = book_text.split()

    return len(words)

def count_characters(book_text: str) -> dict[str, int]:
    characters_count: dict[str, int] = {}
    characters = book_text.lower()

    for character in characters:
        if character in characters_count:
            characters_count[character] += 1
        else:
            characters_count[character] = 1

    return characters_count

def sort_on(char_dict: tuple[str, int]) -> int:
    return char_dict[1]

def chars_dict_to_sorted_list(char_dict: dict[str, int]) -> list[tuple[str, int]]:
    sorted_list: list[tuple[str, int]] = []

    for char in char_dict:
        sorted_list.append((char, char_dict[char]))

    sorted_list = sorted(sorted_list, reverse=True, key=sort_on)

    return sorted_list