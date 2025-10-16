
import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


@pytest.fixture
def mock_llm():
    """Mock LLM for testing"""
    with patch('langchain_community.llms.Ollama') as mock:
        yield mock


@pytest.fixture
def sample_cover_letter_input():
    """Sample input for cover letter generation"""
    return {
        "company_name": "Google",
        "job_title": "Software Engineer",
        "your_experience": "5 years of Python development experience"
    }


@pytest.fixture
def sample_resume():
    """Sample resume text"""
    return """
    John Doe
    john.doe@email.com | (555) 123-4567
    
    EXPERIENCE
    Senior Software Engineer | Tech Company | 2020-Present
    - Developed scalable microservices using Python and FastAPI
    - Led team of 5 engineers in agile environment
    - Reduced system latency by 40% through optimization
    
    Software Engineer | StartUp Inc | 2018-2020
    - Built RESTful APIs serving 100k+ daily requests
    - Implemented CI/CD pipelines using Jenkins and Docker
    
    EDUCATION
    B.S. Computer Science | University | 2018
    
    SKILLS
    Python, FastAPI, Docker, Kubernetes, PostgreSQL, Redis
    """


@pytest.fixture
def sample_job_description():
    """Sample job description"""
    return """
    Senior Software Engineer - Backend
    
    We're looking for an experienced backend engineer to join our team.
    
    Requirements:
    - 5+ years of Python development
    - Experience with microservices architecture
    - Strong understanding of databases (SQL and NoSQL)
    - Experience with cloud platforms (AWS/GCP/Azure)
    - Excellent communication and leadership skills
    
    Nice to have:
    - Kubernetes experience
    - CI/CD pipeline setup
    - Performance optimization experience
    """


@pytest.fixture
def mock_gradio_progress():
    """Mock Gradio progress object"""
    mock = Mock()
    mock.return_value = None
    return mock


# Configure test environment
def pytest_configure(config):
    """Configure pytest"""
    config.addinivalue_line(
        "markers", "integration: mark test as integration test"
    )
    config.addinivalue_line(
        "markers", "performance: mark test as performance test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )


# Skip integration tests if Ollama is not available
def pytest_collection_modifyitems(config, items):
    """Modify test collection"""
    skip_integration = pytest.mark.skip(reason="Integration tests disabled")
    
    for item in items:
        if "integration" in item.keywords:
            if os.getenv("SKIP_INTEGRATION_TESTS") == "true":
                item.add_marker(skip_integration)