from src.extractor import extract_info_with_openai

def test_extract_info_mock(monkeypatch):
    def mock_return(transcription):
        return {"Age": 45, "Recommended Treatment/Procedure": "MRI scan"}

    monkeypatch.setattr("src.extractor.extract_info_with_openai", mock_return)
    result = extract_info_with_openai("Patient with back pain")
    assert "Age" in result
    assert "Recommended Treatment/Procedure" in result
