#!/usr/bin/env python3
"""
prompt-kit: A CLI toolkit for managing, versioning, and reusing AI prompts.

Author: sildover
License: MIT
"""

import json
import os
import sys
import uuid
import argparse
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Dict


DEFAULT_STORE = Path.home() / ".prompt_kit" / "prompts.json"


class PromptStore:
    """Manages loading and saving prompts to a local JSON store."""

    def __init__(self, path: Path = DEFAULT_STORE):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.prompts: List[Dict] = self._load()

    def _load(self) -> List[Dict]:
        if not self.path.exists():
            return []
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.prompts, f, indent=2, ensure_ascii=False)

    def add(self, text: str, tags: List[str] = None, name: str = "") -> Dict:
        """Add a new prompt to the store."""
        prompt = {
            "id": str(uuid.uuid4())[:8],
            "name": name,
            "text": text,
            "tags": tags or [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "version": 1,
        }
        self.prompts.append(prompt)
        self._save()
        return prompt

    def list_all(self, tag: Optional[str] = None) -> List[Dict]:
        """List all prompts, optionally filtered by tag."""
        if tag:
            return [p for p in self.prompts if tag in p.get("tags", [])]
        return self.prompts

    def search(self, keyword: str) -> List[Dict]:
        """Search prompts by keyword in text or name."""
        kw = keyword.lower()
        return [
            p for p in self.prompts
            if kw in p["text"].lower() or kw in p.get("name", "").lower()
        ]

    def get(self, prompt_id: str) -> Optional[Dict]:
        """Get a prompt by its ID."""
        for p in self.prompts:
            if p["id"] == prompt_id:
                return p
        return None

    def delete(self, prompt_id: str) -> bool:
        """Delete a prompt by its ID."""
        before = len(self.prompts)
        self.prompts = [p for p in self.prompts if p["id"] != prompt_id]
        if len(self.prompts) < before:
            self._save()
            return True
        return False

    def export(self, fmt: str = "json", output: Optional[str] = None) -> str:
        """Export prompts to JSON or plain text."""
        if fmt == "json":
            content = json.dumps(self.prompts, indent=2, ensure_ascii=False)
        else:
            lines = []
            for p in self.prompts:
                lines.append(f"[{p['id']}] {p.get('name', 'Untitled')}")
                lines.append(p["text"])
                lines.append("---")
            content = "\n".join(lines)
        if output:
            with open(output, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Exported {len(self.prompts)} prompts to {output}")
        return content


def render_template(text: str, variables: Dict[str, str]) -> str:
    """Replace {variable} placeholders in a prompt."""
    for key, value in variables.items():
        text = text.replace(f"{{{key}}}", value)
    return text


def cmd_add(store: PromptStore, args):
    tags = args.tag or []
    prompt = store.add(text=args.text, tags=tags, name=args.name or "")
    print(f"Added prompt [{prompt['id']}]: {args.text[:60]}...")


def cmd_list(store: PromptStore, args):
    prompts = store.list_all(tag=args.tag)
    if not prompts:
        print("No prompts found.")
        return
    for p in prompts:
        tags_str = ", ".join(p['tags']) if p['tags'] else "no tags"
        print(f"[{p['id']}] {p.get('name', 'Untitled')} | {tags_str}")
        print(f"  {p['text'][:80]}")
        print()


def cmd_search(store: PromptStore, args):
    results = store.search(args.keyword)
    print(f"Found {len(results)} prompt(s) matching '{args.keyword}':")
    for p in results:
        print(f"  [{p['id']}] {p['text'][:80]}")


def cmd_use(store: PromptStore, args):
    prompt = store.get(args.id)
    if not prompt:
        print(f"Prompt '{args.id}' not found.")
        return
    variables = {}
    for item in (args.var or []):
        if "=" in item:
            k, v = item.split("=", 1)
            variables[k.strip()] = v.strip()
    result = render_template(prompt["text"], variables)
    print(result)


def cmd_delete(store: PromptStore, args):
    if store.delete(args.id):
        print(f"Deleted prompt [{args.id}]")
    else:
        print(f"Prompt '{args.id}' not found.")


def cmd_export(store: PromptStore, args):
    store.export(fmt=args.format, output=args.output)


def main():
    parser = argparse.ArgumentParser(
        prog="prompt-kit",
        description="A CLI toolkit for managing AI prompts."
    )
    subparsers = parser.add_subparsers(dest="command")

    # add
    p_add = subparsers.add_parser("add", help="Add a new prompt")
    p_add.add_argument("text", help="The prompt text")
    p_add.add_argument("--tag", action="append", help="Tag(s) for the prompt")
    p_add.add_argument("--name", help="Optional name for the prompt")

    # list
    p_list = subparsers.add_parser("list", help="List all prompts")
    p_list.add_argument("--tag", help="Filter by tag")

    # search
    p_search = subparsers.add_parser("search", help="Search prompts")
    p_search.add_argument("keyword", help="Keyword to search")

    # use
    p_use = subparsers.add_parser("use", help="Use a prompt by ID")
    p_use.add_argument("id", help="Prompt ID")
    p_use.add_argument("--var", action="append", help="Variables in key=value format")

    # delete
    p_del = subparsers.add_parser("delete", help="Delete a prompt by ID")
    p_del.add_argument("id", help="Prompt ID")

    # export
    p_exp = subparsers.add_parser("export", help="Export prompts")
    p_exp.add_argument("--format", choices=["json", "text"], default="json")
    p_exp.add_argument("--output", help="Output file path")

    args = parser.parse_args()
    store = PromptStore()

    commands = {
        "add": cmd_add,
        "list": cmd_list,
        "search": cmd_search,
        "use": cmd_use,
        "delete": cmd_delete,
        "export": cmd_export,
    }

    if args.command in commands:
        commands[args.command](store, args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()