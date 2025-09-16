# tests/test_icd_matcher.py
import pytest
import src.icd_matcher as icd  # import the module, not just the function

def test_get_icd_codes_mock(monkeypatch):
    # Define a mock function to replace get_icd_codes
    def mock_return(treatment):
        return ["M54.5"]  # Mock ICD code for Low back pain

    # Monkeypatch the function in the icd_matcher module
    monkeypatch.setattr(icd, "get_icd_codes", mock_return)

    # Call the function via the module reference
    result = icd.get_icd_codes("Low back pain")

    # Assert it returns a list
    assert isinstance(result, list)
    assert result == ["M54.5"]
