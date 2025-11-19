#!/usr/bin/env python3
"""Render ECS CodeDeploy templates using environment variables."""
import argparse
import os
from pathlib import Path
from string import Template


def parse_args() -> argparse.Namespace:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Render ECS task/appspec templates.")
    parser.add_argument(
        "--templates",
        type=Path,
        default=root / "templates",
        help="Directory that contains template files (default: ./templates).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path.cwd() / "codedeploy",
        help="Destination directory for rendered files (default: ./codedeploy).",
    )
    parser.add_argument(
        "--task-template",
        default="taskdef.json",
        help="Filename of the task definition template (default: taskdef.json).",
    )
    parser.add_argument(
        "--appspec-template",
        default="appspec.yml",
        help="Filename of the AppSpec template (default: appspec.yml).",
    )
    parser.add_argument(
        "--task-output",
        default="taskdef.json",
        help="Rendered task definition output filename (default: taskdef.json).",
    )
    parser.add_argument(
        "--appspec-output",
        default="appspec.yaml",
        help="Rendered AppSpec output filename (default: appspec.yaml).",
    )
    return parser.parse_args()


def load_template(template_dir: Path, filename: str) -> Template:
    return Template((template_dir / filename).read_text())


def build_context() -> dict:
    required = [
        "TASK_FAMILY",
        "TASK_CPU",
        "TASK_MEMORY",
        "TASK_EXECUTION_ROLE_ARN",
        "TASK_ROLE_ARN",
        "CONTAINER_NAME",
        "LOG_GROUP_NAME",
        "AWS_REGION",
        "DYNAMODB_TABLE",
    ]
    context = {key: os.environ[key] for key in required}
    context["CONTAINER_PORT"] = str(int(os.environ["CONTAINER_PORT"]))
    context["IMAGE_PLACEHOLDER"] = os.environ.get("IMAGE_PLACEHOLDER", "<IMAGE1_NAME>")
    return context


def render_files(args: argparse.Namespace, context: dict) -> None:
    args.output.mkdir(parents=True, exist_ok=True)

    task_template = load_template(args.templates, args.task_template)
    appspec_template = load_template(args.templates, args.appspec_template)

    (args.output / args.task_output).write_text(task_template.substitute(context))
    (args.output / args.appspec_output).write_text(appspec_template.substitute(context))


def main() -> None:
    args = parse_args()
    context = build_context()
    render_files(args, context)


if __name__ == "__main__":
    main()
