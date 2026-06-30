def reverse_string(word):
    # Aquí se almacenará el texto invertido
    reversed_word = ""

    for letter in word:
        reversed_word = letter + reversed_word
    return reversed_word
