from pathlib import Path
import sys
import shutil


def copy_file(item: Path, target: Path):
    target_extention_path = target / item.suffix
    if not target_extention_path.exists():
        target_extention_path.mkdir()
    target_file = target_extention_path / item.name
    try:
        shutil.copy(item, target_file)
    except PermissionError as e:
        print(f"Cannot copy file {item}: {e}")


def copy(source: str, target: str = "dist"):
    for item in source.iterdir():
        if item.is_dir():
            target_subdir = target / item.name
            target_subdir.mkdir()
            copy(item, target_subdir)
        if item.is_file():
            copy_file(item, target)


def get_parameters() -> tuple[str, str]:
    if len(sys.argv) != 2:
        raise ValueError("Please provide source paths as command-line arguments")
    source = Path(sys.argv[1])
    target = Path(sys.argv[2] if len(sys.argv) > 2 else "dist")
    return (source, target)


def validate_parameters(source: Path, target: Path) -> None:
    if not source.exists():
        raise FileNotFoundError(f"Source path does not exist: {source}")

    if source.is_file():
        raise ValueError("Source path must be a directory")

    if target.exists() and target.is_file():
        raise ValueError("Target path must be a directory")

    target.mkdir()


def main():
    (source, target) = get_parameters()
    validate_parameters(source, target)
    copy(source, target)


if __name__ == "__main__":
    main()
