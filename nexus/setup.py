from setuptools import setup, find_packages

setup(
    name="nexus-agent",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pydantic>=2.0.0",
        "openai>=1.0.0",
        "anthropic>=0.3.0",
        "httpx>=0.24.0",
        "click>=8.1.0",
        "pyyaml>=6.0.0",
        "rich>=13.0.0",
        "python-dotenv>=1.0.0",
        "beautifulsoup4>=4.12.0",
        "duckduckgo-search>=5.0.0",
    ],
    entry_points={
        "console_scripts": [
            "nexus = nexus.cli.main:main",
        ],
    },
)
