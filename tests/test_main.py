from typer.testing import CliRunner
from src.main import app

runner = CliRunner()

def test_keygen_default():
    result = runner.invoke(app, ["keygen"])
    assert result.exit_code == 0
    assert "CYBERVAULT KEYGEN" in result.stdout

def test_keygen_custom_length():
    result = runner.invoke(app, ["keygen", "--length", "32"])
    assert result.exit_code == 0
    assert "32 chars" in result.stdout

def test_hash():
    result = runner.invoke(app, ["hash", "cyber-pulse"])
    assert result.exit_code == 0
    assert "SHA-256:" in result.stdout
