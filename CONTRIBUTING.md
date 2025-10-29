# Contributing to Hybrid Agent Framework

Thank you for contributing to the Hybrid Agent Framework! This document outlines our contribution process and guidelines.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/hybrid-agent-framework.git`
3. Create a feature branch: `git checkout -b feature/your-feature-name`
4. Set up development environment:
   ```
   pip install -e ".[dev]"
   pytest tests/
   ```

## Code Standards

- **Python**: Follow PEP 8 style guide (use `black` for formatting)
- **Type Hints**: Required for all public functions
- **Tests**: Minimum 80% coverage for new code
- **Documentation**: Include docstrings and usage examples

### Example Function
```python
def route_agent_request(
    prompt: str,
    provider: str,
    temperature: float = 0.7
) -> dict[str, Any]:
    """
    Route request to appropriate AI provider.
    
    Args:
        prompt: Input text for the agent
        provider: "openai" or "claude"
        temperature: Sampling temperature (0-1)
    
    Returns:
        Response dict with status and output
    """
```

## Contribution Types

### Bug Reports
- Use GitHub Issues with "bug" label
- Include: steps to reproduce, expected behavior, actual behavior
- Provide environment details and error logs

### Features
- Open an issue for discussion first
- Large features require design document
- Link pull requests to related issues

### Documentation
- Update README.md for user-facing changes
- Add inline code comments for complex logic
- Include examples for new features

## Pull Request Process

1. Update tests for any new functionality
2. Run linters and tests locally:
   ```
   black . && pylint src/ && pytest tests/
   ```
3. Update CHANGELOG.md with your changes
4. Write clear PR description with:
   - What problem does this solve?
   - How was it tested?
   - Any breaking changes?

## Review Guidelines

- Maintain respectful, constructive feedback
- Address comments within 2-3 days
- Approve requires 1+ maintainer sign-off
- CI checks must pass before merging

## API Key Management

- Never commit API keys or credentials
- Use `.env.example` templates
- Document required environment variables
- Test with mock responses when possible

## Code of Conduct

- Be respectful and inclusive
- No harassment or discrimination
- Report issues to maintainers@hybridagent.dev
- Focus on technical merit of contributions

## Recognition

Contributors will be acknowledged in:
- CONTRIBUTORS.md file
- Release notes
- GitHub contributors page

## Questions?

- Open a discussion in GitHub Discussions
- Check existing issues and documentation
- Contact: contributors@hybridagent.dev

Thank you for helping make Hybrid Agent Framework better!