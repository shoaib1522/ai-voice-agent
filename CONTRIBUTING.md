# Contributing to Voice AI Agent

Thank you for your interest in contributing to the Voice AI Agent project!

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/ai-voice-agent.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `source venv/bin/activate` (Mac/Linux) or `venv\Scripts\activate` (Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Create a .env file with your API keys (use .env.example as template)

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small
- Maximum line length: 100 characters

## Commit Message Format

```
[TYPE] Brief description

Detailed explanation of changes made.
- Bullet point for major changes
- Another important change

Fixes #123 (if applicable)
```

### Types
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `refactor:` Code refactoring
- `test:` Tests
- `perf:` Performance improvement
- `chore:` Build/dependency updates

## Testing

Before submitting:
1. Test your changes locally
2. Verify all services work (ASR, LLM, TTS)
3. Test with sample audio files
4. Check error handling

## Pull Request Process

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Add/update documentation
4. Commit with descriptive messages
5. Push to your fork
6. Open a pull request with:
   - Clear title
   - Description of changes
   - Related issues
   - Testing performed

## Areas for Contribution

### High Priority
- [ ] Multi-language support
- [ ] Real-time streaming transcription
- [ ] Performance optimization
- [ ] Unit and integration tests

### Medium Priority
- [ ] Documentation improvements
- [ ] Example notebooks
- [ ] Docker support
- [ ] Logging enhancements

### Low Priority
- [ ] UI/UX improvements
- [ ] Additional voice options
- [ ] Configuration utilities
- [ ] Analytics/monitoring

## Reporting Issues

Create an issue with:
- Clear title describing the problem
- Steps to reproduce
- Expected vs actual behavior
- System information (OS, Python version)
- Relevant logs or error messages

## Code Review

- Be respectful and constructive
- Ask questions rather than make demands
- Acknowledge good ideas
- Suggest improvements, not just criticisms

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

## Questions?

Feel free to open an issue or discussion for questions!

Thank you for contributing! 🚀
