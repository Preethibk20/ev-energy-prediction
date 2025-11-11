# Contributing to Vehicle Energy Prediction

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## 🎯 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **Screenshots** if applicable
- **Environment details** (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description**
- **Use case** for the enhancement
- **Possible implementation** approach
- **Alternative solutions** you've considered

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following the code style guidelines
3. **Add tests** if applicable
4. **Update documentation** as needed
5. **Ensure tests pass** and code is properly formatted
6. **Submit a pull request** with a clear description

## 💻 Development Setup

### Prerequisites

```bash
# Clone your fork
git clone https://github.com/yourusername/vehicle-energy-prediction.git
cd vehicle-energy-prediction

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest black flake8 mypy
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.
```

### Code Formatting

```bash
# Format code with black
black .

# Check linting
flake8 .

# Type checking
mypy .
```

## 📝 Code Style Guidelines

### Python Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and small
- Maximum line length: 100 characters

### Example

```python
def calculate_energy_consumption(speed: float, rpm: float, load: float) -> float:
    """
    Calculate energy consumption based on vehicle parameters.
    
    Args:
        speed: Vehicle speed in km/h
        rpm: Engine RPM
        load: Engine load percentage
        
    Returns:
        Predicted energy consumption in L/hr
    """
    # Implementation
    pass
```

### Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues and pull requests

Example:
```
Add XGBoost hyperparameter tuning

- Implement grid search for XGBoost parameters
- Add cross-validation support
- Update documentation

Fixes #123
```

## 🔍 Areas for Contribution

### High Priority

- [ ] Add unit tests for core functions
- [ ] Implement model hyperparameter tuning
- [ ] Add data validation and error handling
- [ ] Improve documentation with examples

### Medium Priority

- [ ] Add deep learning models (LSTM, CNN)
- [ ] Implement feature importance visualization
- [ ] Add model explainability (SHAP, LIME)
- [ ] Create Docker container

### Low Priority

- [ ] Add more visualization options
- [ ] Implement A/B testing framework
- [ ] Add internationalization support
- [ ] Create mobile-responsive UI

## 🧪 Testing Guidelines

### Writing Tests

```python
import pytest
from energy_prediction_model import VehicleEnergyPredictor

def test_data_loading():
    """Test that data loads correctly"""
    predictor = VehicleEnergyPredictor()
    data = predictor.load_data(sample_weeks=1)
    assert len(data) > 0
    assert 'Vehicle Speed[km/h]' in data.columns

def test_model_training():
    """Test that models train without errors"""
    predictor = VehicleEnergyPredictor()
    predictor.load_data(sample_weeks=1)
    predictor.preprocess_data()
    predictor.split_data()
    predictor.initialize_models()
    predictor.train_and_evaluate()
    assert len(predictor.results) > 0
```

## 📚 Documentation

### Updating Documentation

- Update README.md for user-facing changes
- Update docstrings for code changes
- Add examples for new features
- Update CHANGELOG.md

### Documentation Style

- Use clear, concise language
- Include code examples
- Add screenshots for UI changes
- Link to relevant resources

## 🔄 Pull Request Process

1. **Update documentation** with details of changes
2. **Update README.md** if needed
3. **Add tests** for new functionality
4. **Ensure all tests pass**
5. **Request review** from maintainers
6. **Address feedback** promptly
7. **Squash commits** if requested

### PR Checklist

- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests pass
- [ ] No merge conflicts

## 🏷️ Issue Labels

- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Documentation improvements
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention needed
- `question`: Further information requested

## 💬 Communication

- **GitHub Issues**: For bugs and feature requests
- **Pull Requests**: For code contributions
- **Discussions**: For questions and ideas

## 📜 Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

**Unacceptable behavior includes:**
- Trolling, insulting/derogatory comments
- Public or private harassment
- Publishing others' private information
- Other unprofessional conduct

## 🎓 Learning Resources

### Machine Learning
- [scikit-learn documentation](https://scikit-learn.org/stable/)
- [XGBoost tutorials](https://xgboost.readthedocs.io/)
- [LightGBM documentation](https://lightgbm.readthedocs.io/)

### Python
- [Python documentation](https://docs.python.org/3/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)

### Streamlit
- [Streamlit documentation](https://docs.streamlit.io/)
- [Streamlit gallery](https://streamlit.io/gallery)

## ❓ Questions?

Feel free to:
- Open an issue with the `question` label
- Contact the maintainers
- Check existing documentation

Thank you for contributing! 🎉
