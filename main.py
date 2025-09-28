class StringReverser:
    def reverse_words(self, input_string):
        """
        Reverses the order of words in a given string.

        Args:
            input_string (str): The string to be processed.

        Returns:
            str: The string with words reversed.
        """
        words = input_string.split()  
        reversed_words = reversed(words)  
        return ' '.join(reversed_words)  