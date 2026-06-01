from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="prompt-kit",
    version="0.1.0",
    author="sildover",
    author_email="sildoverad@gmail.com",
    description="A CLI toolkit for managing, versioning, and reusing AI prompts across projects.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/sildover/prompt-kit",
    py_modules=["prompt_kit"],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "prompt-kit=prompt_kit:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Utilities",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    keywords="prompt management cli ai llm gpt automation",
)