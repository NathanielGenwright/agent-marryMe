# Contributing to Agent MarryMe

Thank you for your interest in contributing to Agent MarryMe! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Issues
- **Search existing issues** first to avoid duplicates
- **Use the issue template** when creating new issues
- **Provide detailed information** including:
  - Operating system and Python version
  - Steps to reproduce the issue
  - Expected vs actual behavior
  - Log files (with sensitive data removed)
  - Sample data files (anonymized)

### Suggesting Features
- **Open a feature request** issue first to discuss the idea
- **Explain the use case** and why it would be valuable
- **Consider backwards compatibility** with existing workflows
- **Provide examples** of how the feature would work

### Code Contributions

#### Development Setup
```bash
# 1. Fork the repository on GitHub
# 2. Clone your fork
git clone https://github.com/your-username/agent-marryMe.git
cd agent-marryMe

# 3. Set up development environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 4. Create a branch for your changes
git checkout -b feature/your-feature-name
```

#### Development Guidelines
- **Follow existing code style** and patterns
- **Add comments** for complex logic
- **Update documentation** for any user-facing changes
- **Test thoroughly** with various file types and sizes
- **Maintain backwards compatibility** when possible

#### Code Style
- Use **descriptive variable names**
- Add **docstrings** for all functions and classes
- Follow **PEP 8** Python style guidelines
- Use **type hints** where helpful
- Keep functions **focused and single-purpose**

#### Testing
```bash
# Run basic functionality test
python test_enhanced.py

# Test with sample data
python demo_workflow.py

# Verify no regressions
python agent_mm.py
```

#### Submitting Changes
1. **Test your changes** thoroughly
2. **Update documentation** if needed
3. **Commit with clear messages**:
   ```bash
   git commit -m "feat: add support for XYZ format"
   git commit -m "fix: handle empty column headers"
   git commit -m "docs: update user manual for new feature"
   ```
4. **Push to your fork** and create a pull request
5. **Respond to review feedback** promptly

## 📁 Project Structure

### Core Files
- `agent_mm.py` - Main application logic
- `USER_MANUAL.md` - User documentation
- `README.md` - Project overview
- `requirements.txt` - Python dependencies

### Development Files
- `test_enhanced.py` - Basic functionality tests
- `demo_workflow.py` - Demo with sample data
- `test_matching.py` - Data exploration utilities

### Generated/Runtime Files
- `backup/` - Automatic file backups
- `output/` - Processing results
- `logs/` - Operation logs
- `favorites.json` - Saved user configurations

## 🎯 Areas for Contribution

### High Priority
- **Performance optimizations** for large files
- **Additional file format support** (JSON, XML)
- **Error handling improvements**
- **User experience enhancements**
- **Documentation improvements**

### Medium Priority
- **Multi-column matching** support
- **Custom data transformations**
- **Advanced filtering options**
- **GUI interface option**
- **Report generation features**

### Future Considerations
- **Database connectivity**
- **Cloud storage integration**
- **Scheduled processing**
- **Email notifications**
- **Multi-file batch processing**

## 🧪 Testing Guidelines

### Manual Testing Checklist
- [ ] Basic two-file processing
- [ ] Large file handling (1000+ rows)
- [ ] Error conditions (missing files, bad data)
- [ ] Favorites save/load functionality
- [ ] Go back/restart options
- [ ] File backup and cleanup
- [ ] Log file generation

### Test Data Requirements
- **Use anonymized data** only
- **Include edge cases** (empty cells, special characters)
- **Test various file sizes**
- **Cover different data types** (text, numbers, dates)

### Performance Testing
- Monitor **memory usage** during processing
- Test **file processing speed** benchmarks
- Verify **backup creation time**
- Check **log file size growth**

## 📚 Documentation Standards

### Code Documentation
- **Docstrings** for all public functions
- **Inline comments** for complex logic
- **Type hints** for function parameters
- **Examples** in docstrings where helpful

### User Documentation
- **Step-by-step instructions** with screenshots
- **Common use cases** and examples
- **Troubleshooting guides** for known issues
- **FAQ updates** for frequent questions

### Commit Messages
Follow [Conventional Commits](https://www.conventionalcommits.org/):
```
feat: add new feature
fix: bug fix
docs: documentation changes
style: formatting changes
refactor: code restructuring
test: adding or updating tests
chore: maintenance tasks
```

## 🐛 Bug Fix Process

1. **Reproduce the issue** locally
2. **Create a test case** that demonstrates the bug
3. **Fix the root cause** (not just symptoms)
4. **Verify the fix** doesn't break existing functionality
5. **Update tests** to prevent regression
6. **Document the fix** in commit message and PR

## ✨ Feature Development Process

1. **Discuss the feature** in an issue first
2. **Design the interface** and user experience
3. **Implement incrementally** with small commits
4. **Add comprehensive tests**
5. **Update documentation**
6. **Get feedback** through draft PR
7. **Polish and finalize**

## 🔒 Security Considerations

### Data Privacy
- **Never log sensitive data** (only column names, not values)
- **Use local processing only** (no network requests)
- **Respect user data** in all operations
- **Provide clear data handling info** to users

### Code Security
- **Validate all inputs** from files and user prompts
- **Handle file paths safely** to prevent directory traversal
- **Use secure file operations**
- **Avoid shell injection** vulnerabilities

## 📞 Getting Help

### Development Questions
- **Check existing issues** and documentation first
- **Open a discussion issue** for complex questions
- **Provide context** about what you're trying to achieve
- **Include relevant code snippets** and error messages

### Review Process
- All contributions are **reviewed** before merging
- Reviews focus on **functionality, code quality, and documentation**
- **Address feedback promptly** and ask questions if unclear
- **Be open to suggestions** and alternative approaches

## 🎉 Recognition

Contributors will be:
- **Listed in the project README**
- **Credited in release notes**
- **Acknowledged in relevant documentation**
- **Thanked in commit messages**

## 📄 License

By contributing to Agent MarryMe, you agree that your contributions will be licensed under the same MIT License that covers the project.

---

**Thank you for helping make Agent MarryMe better for everyone! 🚀**