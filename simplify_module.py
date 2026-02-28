def simplify_text(text):
    simple_words = {
        "utilize": "use",
        "approximately": "about",
        "demonstrate": "show",
        "assistance": "help",
        "facilitate": "make easier"
    }

    for word, simple in simple_words.items():
        text = text.replace(word, simple)

    return {
        "status": "success",
        "simplified_text": text
    }