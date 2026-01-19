import pytest
import sys
import os

# Ensure the server module can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from server import add, completion

def test_add():
    assert add(10, 20) == 30
    assert add(0, 0) == 0

def test_completion_valid_model():
    result = completion("gpt-4", "Hello world")
    assert isinstance(result, str)
    assert "Hello" in result

def test_completion_invalid_model():
    with pytest.raises(ValueError, match="Model invalid-model not supported"):
        completion("invalid-model", "test")

def test_completion_specific_responses():
    # Test "meaning of life"
    result = completion("gpt-4", "What is the meaning of life?")
    assert "42" in result

    # Test "hello"
    result = completion("gpt-4", "Hello there")
    assert "simulated AI response" in result

    # Test "who are you"
    result = completion("llama-3-70b", "Who are you?")
    assert "llama-3-70b" in result
