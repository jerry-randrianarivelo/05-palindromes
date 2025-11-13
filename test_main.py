import pytest
from main import ispalindrome


def test_palindromes_simples():
    """Test les palindromes simples"""
    assert ispalindrome("radar") == True
    assert ispalindrome("kayak") == True
    assert ispalindrome("level") == True
    assert ispalindrome("rotor") == True


def test_non_palindromes():
    """Test les non-palindromes"""
    assert ispalindrome("civique") == False
    assert ispalindrome("deifie") == False
    assert ispalindrome("hello") == False


def test_palindromes_avec_accents():
    """Test les palindromes avec accents"""
    assert ispalindrome("été") == True
    assert ispalindrome("ici") == True
