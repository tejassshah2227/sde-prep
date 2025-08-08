# Given a words.txt file containing a newline-delimited list of dictionary
# words, please implement the Anagrams class so that the get_anagrams() method
# returns all anagrams from words.txt for a given word.
#
# Bonus requirements:
#   - Optimise the code for fast retrieval
#   - Write more tests
#   - Thread safe implementation

import unittest

class Anagrams:

    def __init__(self, filepath='words.txt'):
        #self.words = open('words.txt').readlines()
        
        #the above code was adding newline at the end of each string so using strip() to rmeove trailing and also converted
        # strings to lowercase for consistency
        
        with open(filepath) as f:
            self.words = [line.strip().lower() for line in f]

    def get_anagrams(self, word):
        #print(self.words)
        word = word.lower()
        
        '''
        Anagram = two words that have exact same charachters , but re-organized in a different way. 
        However, they would be exactly same when they are sorted.add()
        For eg: [eat and tea] are reformation of 'a', 'e' , 't'
        So, just sorted the input word which came as an argument and then matched it for every sorted
        word in text file for a match
        '''
        sorted_word = sorted(word)
        
        return [w for w in self.words if sorted(w) == sorted_word]


class TestAnagrams(unittest.TestCase):

    def test_file_loading(self):
    # Set up a controlled words file
        test_data = ['Apple\n', 'banana\n', 'Cherry\n']
        
        with open('test_words.txt', 'w') as f:
            f.writelines(test_data)

        anagrams = Anagrams('test_words.txt')
        expected_words = ['apple', 'banana', 'cherry']

        self.assertEqual(sorted(anagrams.words), sorted(expected_words))
    
    def test_anagrams(self):
        anagrams = Anagrams()
        #print(f"anagram for plates:{anagrams.get_anagrams('plates')}")
        #print(f"\n\nanagram for eat:{anagrams.get_anagrams('eat')}")
        self.assertEqual(anagrams.get_anagrams('plates'), ['palest', 'pastel', 'petals', 'plates', 'staple'])
        self.assertEqual(anagrams.get_anagrams('eat'), ['ate', 'eat', 'tea'])

    def test_no_anagrams(self):
        anagrams = Anagrams()
        self.assertEqual(anagrams.get_anagrams('xyz'), [])

    def test_empty_input(self):
        anagrams = Anagrams()
        self.assertEqual(anagrams.get_anagrams(''), [])
    
    
    def test_duplicate_words(self):
        anagrams = Anagrams()
        result = sorted(anagrams.get_anagrams('tea'))
        expected = sorted(['ate', 'eat', 'tea'])
        self.assertEqual(result, expected)
if __name__ == '__main__':
    unittest.main()