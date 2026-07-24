# Contributing to Agentic AI Projects

We welcome contributions from the community! This document provides guidelines and instructions for contributing.

## Code of Conduct

Be respectful, inclusive, and professional in all interactions.

## Getting Started

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linting
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/agenti-ai-projects.git
cd agenti-ai-projects

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Install pre-commit hooks
pre-commit install
```

## Code Style

- Follow PEP 8
- Use type hints
- Write docstrings for all functions and classes
- Format with black
- Lint with flake8

## Testing

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov

# Run specific test file
pytest tests/test_agent.py
```

## Pull Request Process

1. Update documentation as needed
2. Add tests for new functionality
3. Ensure all tests pass
4. Update CHANGELOG.md
5. Describe your changes clearly in the PR

## Reporting Issues

Use GitHub Issues to report bugs. Include:
- Clear description
- Steps to reproduce
- Expected vs actual behavior
- Python version and environment

## Feature Requests

Suggestions are welcome! Describe:
- Use case
- Expected behavior
- Potential implementation approach

## Documentation

Help improve documentation:
- Fix typos
- Clarify explanations
- Add examples
- Improve structure

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing!