from pathlib import Path

FOLDER = (Path(__file__).parent / "policies").resolve()


def read_policy(name: str) -> str:
    """Read one policy file, and nothing outside the policies folder."""
    path = (FOLDER / f"{name}.txt").resolve()
    if not path.is_relative_to(FOLDER) or not path.is_file():
        return f"There is no policy called {name!r}."
    return path.read_text(encoding="utf-8").strip()


if __name__ == "__main__":
    print(read_policy("returns"))
    print(read_policy("../../ch11-test-deploy-monitor/requirements"))
    print(read_policy("/etc/hostname"))
