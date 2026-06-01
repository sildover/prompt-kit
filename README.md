# prompt-kit

> A lightweight CLI toolkit for managing, versioning, and reusing AI prompts across projects.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

---

## Overview

`prompt-kit` is an open-source command-line tool that helps developers and AI practitioners manage their prompt libraries efficiently. Instead of scattering prompts across files, notes, or codebases, prompt-kit gives you a structured, version-controlled workspace for all your AI prompts.

Built for developers who work with LLMs daily — whether you're building AI pipelines, automating workflows, or experimenting with GPT, Claude, or Gemini.

---

## Features

- **Save & organize** prompts with tags and categories
- **Version control** — track changes to prompts over time
- **Search** your prompt library by keyword or tag
- **Export** prompts to JSON, YAML, or plain text
- **Share** prompt collections via GitHub or local files
- **Template variables** — reuse prompts with dynamic placeholders

---

## Installation

```bash
pip install prompt-kit
```

Or install from source:

```bash
git clone https://github.com/sildover/prompt-kit.git
cd prompt-kit
pip install -e .
```

---

## Quick Start

```bash
# Add a new prompt
prompt-kit add "Summarize the following text in 3 bullet points: {text}" --tag summarize

# List all prompts
prompt-kit list

# Search prompts by tag
prompt-kit search --tag summarize

# Use a prompt with variables
prompt-kit use <prompt-id> --var text="Hello world"

# Export your prompt library
prompt-kit export --format json --output my-prompts.json
```

---

## Use Cases

- **AI Engineers** building LLM-powered apps who need reusable prompt components
- **Automation developers** managing prompt pipelines across multiple projects
- **Researchers** experimenting with prompt variations and needing version history
- **Teams** sharing standardized prompts across codebases

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.