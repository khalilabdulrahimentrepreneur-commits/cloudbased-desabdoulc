# Contributing to cloudbased-desabdoulc

Thank you for your interest in contributing to this project! We welcome contributions
from the community and appreciate your effort to improve this software.

## Important Note on Copyright & Licensing

This project has **dual copyright holders** with separate contributions:

- **DEVKHALIL (Khalil Abdulrahim):** Backend infrastructure, APIs, DevOps
- **BAM:** Frontend, UI/UX, testing, documentation

When contributing, please understand which copyright holder's license applies to
your contribution, or reach out to discuss dual licensing options.

---

## Getting Started

1. **Fork the Repository**: Click the "Fork" button on GitHub to create your own copy.

2. **Clone Your Fork**: 
   ```bash
   git clone https://github.com/YOUR_USERNAME/cloudbased-desabdoulc.git
   cd cloudbased-desabdoulc
   ```

3. **Create a Branch**: 
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Contribution Guidelines

### Code of Conduct
Please read and adhere to our [Code of Conduct](CODE_OF_CONDUCT.md) in all interactions.

### Reporting Bugs
- Check if the bug has already been reported in the Issues section
- Provide a clear description of the bug
- Include steps to reproduce the issue
- Share your environment details (OS, version, etc.)
- Attach screenshots or error logs if applicable

### Suggesting Features
- Check existing issues to avoid duplicates
- Clearly describe the feature and its benefits
- Explain why this feature would be useful
- Include relevant examples or use cases

### Submitting Pull Requests

1. **Identify the Right Component:**
   - Backend/API changes → DEVKHALIL's domain
   - Frontend/UI changes → BAM's domain
   - If unclear, mention both in your PR

2. **Code Quality:**
   - Follow consistent code style and conventions
   - Write clear, descriptive commit messages
   - Update documentation as needed
   - Add tests for new functionality
   - Ensure all tests pass before submitting

3. **PR Description:**
   - Clearly describe what was changed and why
   - Reference related issues using `Closes #issue-number`
   - Specify which component(s) are affected
   - Note any breaking changes

4. **Copyright & Licensing:**
   ```
   By contributing to this project, you agree to license your work under:
   - MIT License (if contributing to backend/DEVKHALIL's components)
   - [BAM's license] (if contributing to frontend/BAM's components)
   - Or contact the copyright holders to arrange alternative licensing
   ```

### Code Style Guidelines

- **Indentation:** 2 or 4 spaces (consistent with codebase)
- **Naming:** Use meaningful variable and function names
- **Comments:** Add comments for complex logic
- **Functions:** Keep functions focused and modular
- **Testing:** Write tests alongside code changes

---

## Development Workflow

```bash
# Create a feature branch with descriptive name
git checkout -b feature/my-feature

# Make your changes
# Test your changes thoroughly

# Commit with clear, descriptive messages
git commit -m "Add feature: description of what was added"

# Push to your fork
git push origin feature/my-feature

# Create a Pull Request on GitHub
```

## Pull Request Process

1. Ensure the PR title clearly describes the changes
2. Provide a detailed description of what was changed and why
3. Link related issues using `Closes #issue-number`
4. Specify which component(s) are affected
5. Include any licensing notes if relevant
6. Wait for code review feedback from maintainers
7. Address any requested changes
8. Once approved, your PR will be merged

## Questions or Need Help?

- **Project Questions:** Check README.md for documentation
- **Contribution Questions:** See this file
- **Licensing Questions:** Contact DEVKHALIL or BAM
- **General Issues:** Open a discussion or issue

## Recognition

All contributors will be acknowledged in:
- The AUTHORS file
- Project release notes
- GitHub contributor statistics

---

## Special Notes

### For Backend Contributors (DEVKHALIL's Domain)
- Focus on API quality and performance
- Ensure database migrations are reversible
- Document API changes thoroughly
- Consider backward compatibility

### For Frontend Contributors (BAM's Domain)
- Maintain consistent UI/UX standards
- Test across multiple browsers
- Optimize for accessibility
- Follow design system guidelines

---

**Thank you for contributing! 🎉**

---

**Copyright (c) 2024-2026**
- DEVKHALIL (Khalil Abdulrahim) - MIT License
- BAM - [Pending specification]

See LICENSE-DEVKHALIL, NOTICE, and COPYRIGHT for details.