def ispalindrome(text):
    """
    Return True if s is a palindrome, False otherwise.

    This works because the defination of palindrone means a word, phrase, or sequence that reads the same backwards as forwards
    """

    text = text.lower() # this convert the text to small letter althrough '''

    cleaned_text = text.replace(" ","") # This replaced the space in the string

    reversed_text = cleaned_text[::-1] # Reversing the text to fit a palindrone 

    #compare the original and reversed versions
    if cleaned_text == reversed_text:
        return True
    else:
        return False
    
print(ispalindrome("Racecar"))
print(ispalindrome("Hello"))
print(ispalindrome("A man a plan a canal Panama"))
