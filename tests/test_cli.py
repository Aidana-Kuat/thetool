import shutil
import subprocess


def test_cli_reports_pass_error_and_timeout(tmp_path):
    target = tmp_path / "sample program.py"
    target.write_text(
        "import sys\n"
        "import time\n"
        "mode = sys.argv[1]\n"
        "if mode == 'slow':\n"
        "    time.sleep(30)\n"
        "elif mode == 'error':\n"
        "    sys.exit(7)\n"
        "else:\n"
        "    print('sample output')\n",
        encoding="utf-8",
    )

    command = shutil.which("thetool")
    assert command is not None, "Install the project before running the CLI test"
    result = subprocess.run(
        [command, str(target), "slow", "error", "ok"],
        capture_output=True,
        text=True,
        check=True,
        timeout=15,
    )

    assert result.stdout.splitlines() == [
        'Input: "slow"',
        "TIMEOUT",
        "",
        'Input: "error"',
        "ERROR",
        "",
        'Input: "ok"',
        "sample output",
        "PASS",
        "",
    ]
