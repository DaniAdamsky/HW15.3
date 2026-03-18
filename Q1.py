fruits = ["apple","banana","kiwi","grape","melon","pear"]
def group_words_by_length(words: list) -> dict:
    """
    :param words: list of words
    :return: dict { <length>: [list of words with that length] }
    """
    dict1 = {}
    for fruit in fruits:
        length = len(fruit)
        if length not in dict1:
            dict1[length] = []
            dict1[length].append(fruit)
        else:
            dict1[length].append(fruit)
    return dict1
