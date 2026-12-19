import pytest

from chutter import __version__
from chutter.cli import main


def test_version(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_scan_directory(tmp_path, capsys):
    assert main(["scan", str(tmp_path)]) == 0
    assert "scanning" in capsys.readouterr().out


def test_scan_missing_directory(tmp_path, capsys):
    assert main(["scan", str(tmp_path / "missing")]) == 2
    assert "not a directory" in capsys.readouterr().err
