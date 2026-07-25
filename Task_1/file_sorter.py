from argparse import ArgumentParser
from pathlib import Path
import shutil


def parse_arguments():
    """Parse command-line arguments."""
    parser = ArgumentParser(
        description="Recursively copy and sort files by extension."
    )

    parser.add_argument(
        "source",
        type=Path,
        help="Path to the source directory.",
    )

    parser.add_argument(
        "destination",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Path to the destination directory.",
    )

    return parser.parse_args()

def copy_files_recursively(
    source: Path,
    destination: Path,
) -> None:
    """Recursively copy files into directories grouped by file extension."""

    for item in source.iterdir():
        if item.is_dir():
            copy_files_recursively(item, destination)

        elif item.is_file():
            extension = item.suffix.removeprefix(".")

            if not extension:
                extension = "no_extension"

            target_directory = destination / extension

            target_directory.mkdir(
                parents=True,
                exist_ok=True,
            )

            shutil.copy2(item, target_directory / item.name)

def main() -> None:
    """Run the file sorting application."""
    args = parse_arguments()

    if not args.source.exists():
        print("Source directory does not exist.")
        return

    if not args.source.is_dir():
        print("Source path is not a directory.")
        return

    copy_files_recursively(args.source, args.destination)


if __name__ == "__main__":
    try:
        main()
    except PermissionError:
        print("Permission denied.")
    except OSError as error:
        print(f"Error: {error}")