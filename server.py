

from pathlib import Path
from mcp.server import MCPServer

mcp = MCPServer("my-first-server")
NOTES = Path(__file__).parent / "notes.txt"


@mcp.tool()
def save_note(text: str) -> str:
    """Save a note for the user."""
    with NOTES.open("a", encoding="utf-8") as file:
        file.write(text + "\n")
    return "Note saved."

@mcp.tool()
def read_notes() -> str:
    """Read all saved notes."""
    if not NOTES.exists():
        return "No notes yet."
    with NOTES.open("r", encoding="utf-8") as file:
        return file.read()

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


if __name__ == "__main__":
    mcp.run()

