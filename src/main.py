import secrets
import string
import hashlib
import typer
from rich.console import Console
from rich.panel import Panel

app = typer.Typer(help="CyberVault CLI — secure password generator & hash verifier.")
console = Console()

@app.command()
def keygen(length: int = 24):
    """Generate a cryptographically strong password."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*_-+="
    password = "".join(secrets.choice(alphabet) for _ in range(length))
    console.print(Panel.fit(f"[bold cyan]CYBERVAULT KEYGEN ({length} chars)[/bold cyan]\n[bold green]{password}[/bold green]"))

@app.command()
def hash(text: str):
    """Generate a SHA-256 fingerprint for any string."""
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    console.print(f"[bold magenta]SHA-256:[/bold magenta] [cyan]{digest}[/cyan]")

if __name__ == "__main__":
    app()
