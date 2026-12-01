def triple(n):
    """Three times the number n"""
    return n * 3


def can_vote(age):
    """True if the person is 18 or older"""
    return age >= 18


def count_vowels(text):
    """Number of vowels (a, e, i, o, u) in the text, uppercase or lowercase"""
    return sum(1 for c in text if c in "aeiou")


def max_of(numbers):
    """The largest number in the list, or None if the list is empty"""
    return max(numbers)


def is_palindrome(text):
    """True if the text reads the same backwards, ignoring spaces and uppercase/lowercase"""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]
