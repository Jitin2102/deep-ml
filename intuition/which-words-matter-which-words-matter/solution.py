import math


def importance(times_in_doc, docs_with_word, total_docs):
    if times_in_doc == 0 or docs_with_word == 0:
        return 0.0
    return times_in_doc * math.log(total_docs / docs_with_word)


