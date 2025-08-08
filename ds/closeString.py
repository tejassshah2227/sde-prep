from collections import Counter
def are_strings_closed(word1, word2):
    #print(Counter(word1), Counter(word2))
    return set(word1) == set(word2)

# Test cases
print(are_strings_closed("cabbba", "abbccc"))  # True
print(are_strings_closed("abc", "bac"))        # True
print(are_strings_closed("a", "aa"))     