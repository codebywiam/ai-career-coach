
import pytest
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Mock the Ollama import before importing app
with patch('langchain_community.llms.Ollama'):
    from app import (
        generate_cover_letter,
        enhance_resume,
        get_career_advice,
        prepare_interview,
        analyze_skills_gap
    )


class TestCoverLetterGenerator:
    """Tests for cover letter generation"""
    
    @patch('app.llm')
    def test_generate_cover_letter_success(self, mock_llm):
        """Test successful cover letter generation"""
        # Arrange
        mock_llm.invoke.return_value = "Dear Hiring Manager, This is a cover letter..."
        
        # Act
        result = generate_cover_letter(
            company_name="Google",
            job_title="Software Engineer",
            your_experience="5 years Python development"
        )
        
        # Assert
        assert isinstance(result, str)
        assert len(result) > 0
        mock_llm.invoke.assert_called_once()
    
    @patch('app.llm')
    def test_generate_cover_letter_empty_fields(self, mock_llm):
        """Test cover letter generation with empty fields"""
        # Act
        result = generate_cover_letter("", "", "")
        
        # Assert
        assert "⚠️" in result
        assert "fill in all fields" in result.lower()
        mock_llm.invoke.assert_not_called()
    
    @patch('app.llm')
    def test_generate_cover_letter_exception(self, mock_llm):
        """Test cover letter generation with exception"""
        # Arrange
        mock_llm.invoke.side_effect = Exception("Connection error")
        
        # Act
        result = generate_cover_letter("Google", "SWE", "Experience")
        
        # Assert
        assert "❌" in result
        assert "Error" in result


class TestResumeEnhancer:
    """Tests for resume enhancement"""
    
    @patch('app.llm')
    def test_enhance_resume_success(self, mock_llm):
        """Test successful resume enhancement"""
        # Arrange
        mock_llm.invoke.return_value = "Enhanced resume content..."
        
        # Act
        result = enhance_resume(
            job_description="Looking for Python developer",
            your_resume="Software Engineer with 5 years experience"
        )
        
        # Assert
        assert isinstance(result, str)
        assert len(result) > 0
        mock_llm.invoke.assert_called_once()
    
    @patch('app.llm')
    def test_enhance_resume_empty_fields(self, mock_llm):
        """Test resume enhancement with empty fields"""
        # Act
        result = enhance_resume("", "")
        
        # Assert
        assert "⚠️" in result
        mock_llm.invoke.assert_not_called()


class TestCareerAdvisor:
    """Tests for career advice"""
    
    @patch('app.llm')
    def test_get_career_advice_success(self, mock_llm):
        """Test successful career advice generation"""
        # Arrange
        mock_llm.invoke.return_value = "Career advice content..."
        
        # Act
        result = get_career_advice(
            job_title="Data Scientist",
            your_resume="ML Engineer background"
        )
        
        # Assert
        assert isinstance(result, str)
        assert len(result) > 0
        mock_llm.invoke.assert_called_once()


class TestInterviewPrep:
    """Tests for interview preparation"""
    
    @patch('app.llm')
    def test_prepare_interview_success(self, mock_llm):
        """Test successful interview prep generation"""
        # Arrange
        mock_llm.invoke.return_value = "Q1: Tell me about yourself..."
        
        # Act
        result = prepare_interview(
            company_name="Amazon",
            job_title="Software Engineer",
            your_experience="Backend development"
        )
        
        # Assert
        assert isinstance(result, str)
        assert len(result) > 0
        mock_llm.invoke.assert_called_once()


class TestSkillsGapAnalysis:
    """Tests for skills gap analysis"""
    
    @patch('app.llm')
    def test_analyze_skills_gap_success(self, mock_llm):
        """Test successful skills gap analysis"""
        # Arrange
        mock_llm.invoke.return_value = "Skills Gap Analysis:\n1. Matching Skills..."
        
        # Act
        result = analyze_skills_gap(
            job_requirements="Python, Docker, Kubernetes",
            your_resume="Python developer with Docker experience"
        )
        
        # Assert
        assert isinstance(result, str)
        assert len(result) > 0
        mock_llm.invoke.assert_called_once()


class TestPromptTemplates:
    """Tests for prompt templates"""
    
    def test_cover_letter_prompt_format(self):
        """Test cover letter prompt formatting"""
        from app import COVER_LETTER_PROMPT
        
        assert "{job_title}" in COVER_LETTER_PROMPT
        assert "{company_name}" in COVER_LETTER_PROMPT
        assert "{your_experience}" in COVER_LETTER_PROMPT
    
    def test_resume_enhancement_prompt_format(self):
        """Test resume enhancement prompt formatting"""
        from app import RESUME_ENHANCEMENT_PROMPT
        
        assert "{job_description}" in RESUME_ENHANCEMENT_PROMPT
        assert "{your_resume}" in RESUME_ENHANCEMENT_PROMPT


class TestErrorHandling:
    """Tests for error handling"""
    
    @patch('app.llm')
    def test_network_error_handling(self, mock_llm):
        """Test handling of network errors"""
        # Arrange
        mock_llm.invoke.side_effect = ConnectionError("Network error")
        
        # Act
        result = generate_cover_letter("Google", "SWE", "Experience")
        
        # Assert
        assert "❌" in result
        assert "Error" in result
    
    @patch('app.llm')
    def test_timeout_error_handling(self, mock_llm):
        """Test handling of timeout errors"""
        # Arrange
        mock_llm.invoke.side_effect = TimeoutError("Request timeout")
        
        # Act
        result = enhance_resume("Job desc", "Resume")
        
        # Assert
        assert "❌" in result


# Integration tests
class TestIntegration:
    """Integration tests (require Ollama to be running)"""
    
    @pytest.mark.integration
    @pytest.mark.skipif(
        os.getenv("SKIP_INTEGRATION_TESTS") == "true",
        reason="Integration tests disabled"
    )
    def test_full_cover_letter_generation(self):
        """Test full cover letter generation flow"""
        # This would require Ollama to be running
        pass


# Fixtures
@pytest.fixture
def sample_resume():
    """Sample resume for testing"""
    return """
    John Doe
    Software Engineer
    
    Experience:
    - 5 years Python development
    - Built scalable web applications
    - Led team of 3 developers
    """


@pytest.fixture
def sample_job_description():
    """Sample job description for testing"""
    return """
    Looking for a Senior Software Engineer with:
    - 5+ years Python experience
    - Cloud infrastructure knowledge
    - Team leadership experience
    """


# Performance tests
class TestPerformance:
    """Performance tests"""
    
    @pytest.mark.performance
    @patch('app.llm')
    def test_response_time(self, mock_llm):
        """Test that functions complete within acceptable time"""
        import time
        
        mock_llm.invoke.return_value = "Test response"
        
        start = time.time()
        generate_cover_letter("Google", "SWE", "Experience")
        duration = time.time() - start
        
        assert duration < 1.0  # Should complete in less than 1 second (mocked)