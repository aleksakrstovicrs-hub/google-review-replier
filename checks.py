def has_signature(reply):
    last_line = reply.strip().splitlines()[-1]
    return "artmoment" in last_line.lower()

def has_right_length(reply):
    sentences = reply.count(".") + reply.count("!") + reply.count("?")
    return 2 <= sentences <= 4