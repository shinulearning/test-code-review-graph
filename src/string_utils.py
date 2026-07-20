"""String utilities with intentional issues."""

def reverse(s):
    """Reverse a string."""
    return s[::-1]

def count_vowels(s):
    """Count vowels in a string. Bug: doesn't handle uppercase."""
    vowels = 'aeiou'
    return sum(1 for c in s if c in vowels)

def is_palindrome(s):
    """Check if string is palindrome. Bug: case sensitive."""
    return s == s[::-1]

def capitalize_words(s):
    """Capitalize each word in a string."""
    return ' '.join(word.capitalize() for word in s.split())
