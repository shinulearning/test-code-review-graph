"""Tests for string utilities."""

from src.string_utils import reverse, count_vowels, is_palindrome, capitalize_words

def test_reverse():
    assert reverse("hello") == "olleh"

def test_count_vowels():
    assert count_vowels("hello") == 2
    # TODO: add test for uppercase vowels

def test_is_palindrome():
    assert is_palindrome("racecar") == True
    # TODO: add test for case-insensitive palindromes

def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
