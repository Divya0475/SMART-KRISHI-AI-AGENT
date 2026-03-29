def validate_advice(advice):
    banned_words = ["poison", "illegal"]

    for word in banned_words:
        if word in advice.lower():
            return "Unsafe advice detected. Consult agriculture expert."

    return advice