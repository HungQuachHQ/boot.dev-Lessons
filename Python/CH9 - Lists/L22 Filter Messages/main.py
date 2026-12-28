def filter_messages(messages):
    filtered = []
    counts = []

    for i in range(len(messages)):
        words = messages[i].split()
        good_words = []
        counter = 0
        for i in range(len(words)):
            if words[i] == "dang":
                counter += 1
            else:
                good_words.append(words[i])
        filtered_message = " ".join(good_words)
        
        filtered.append(filtered_message)
        counts.append(counter)

    return filtered, counts