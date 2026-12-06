def has_signature(reply):
    last_line = reply.strip().splitlines()[-1]
    return "artmoment" in last_line.lower()

def has_no_forbidden_words(reply):
    forbidden_words = ["povraćaj", "refund", "popust", "besplatano", "free", "compensation", "odšteta"]
    for word in forbidden_words:
        if word in reply.lower():
            return False
    return True

def has_right_length(reply):
    sentences = reply.count(".") + reply.count("!") + reply.count("?")
    return 2 <= sentences <= 4
