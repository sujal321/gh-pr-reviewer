from setuptools import setup, find_packages

setup(
    name="gh-pr-reviewer",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "requests>=2.28.0",
        "python-dotenv>=0.19.0",
    ],
    entry_points={
        "console_scripts": [
            "gh-pr-reviewer=gh_pr_reviewer.cli:main",
        ],
    },
    python_requires=">=3.8",
)
