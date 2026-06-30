def reverse_string(word):
    # Aquí se almacenará el texto invertido
    reversed_word = ""

    word = word.strip().lower()

    if not word:
        return "Please enter some text."

    for letter in word:
        reversed_word = letter + reversed_word
    return reversed_word
