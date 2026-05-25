# gh-pr-reviewer

A CLI tool that uses AI to analyze and review GitHub Pull Requests. It fetches the PR diff and provides intelligent feedback on code changes, potential issues, and suggestions for improvement.

## Features

- **AI-Powered Review**: Leverages GitHub Models API to analyze PR changes
- **Diff Analysis**: Fetches and analyzes the complete PR diff
- **File-by-File Feedback**: Comments on individual files when relevant
- **Summary Report**: Provides an overall assessment of the PR
- **Configurable**: Set your preferred model and review style

## Installation

```bash
# Clone the repository
git clone https://github.com/sujal321/gh-pr-reviewer.git
cd gh-pr-reviewer

# Install dependencies
pip install -r requirements.txt

# Install the CLI tool
pip install -e .
```

## Usage

```bash
# Review a PR
gh-pr-reviewer review --repo owner/repo --pr 123

# Review with a specific model
gh-pr-reviewer review --repo owner/repo --pr 123 --model gpt-4

# Review with verbose output
gh-pr-reviewer review --repo owner/repo --pr 123 --verbose

# Set your GitHub token (or use GH_TOKEN env var)
export GH_TOKEN=your_github_token_here
```

## Configuration

Create a `.env` file or set environment variables:

```bash
GH_TOKEN=your_github_token_here
GITHUB_MODELS_API_KEY=your_api_key_here
```

## License

MIT License - see LICENSE file for details.
