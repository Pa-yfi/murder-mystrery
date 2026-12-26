"""وقتی سرور کلید را رد می‌کند، لاگ باید همان یک خطی را بدهد که روی سرور پیست می‌شود — و هرگز کلیدِ خصوصی را."""
import os
import shutil
import subprocess
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _connect_script() -> str:
    text = (ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8")
    step = text.split("- name: Connect to the VPS", 1)[1].split("\n      - name:", 1)[0]
    return textwrap.dedent(step.split("run: |\n", 1)[1])


@pytest.mark.skipif(not shutil.which("ssh-keygen"), reason="ssh-keygen لازم است")
def test_refused_key_prints_the_line_that_fixes_it(tmp_path):
    key = tmp_path / "k"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", "x", "-f", str(key)], check=True)
    fake = tmp_path / "bin"
    fake.mkdir()
    host = tmp_path / "host"                      # هویتِ سروری که جواب داده
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", "root@vps", "-f", str(host)], check=True)
    host_pub = Path(f"{host}.pub")
    known = tmp_path / "run/ssh/known_hosts"
    seen = f"echo \"203.0.113.10 $(cut -d' ' -f1,2 {host_pub})\" > {known}; "
    for name, body in {"ssh": seen + "echo 'u@h: Permission denied (publickey).' >&2; exit 255", "sleep": "exit 0"}.items():
        (fake / name).write_text(f"#!/bin/sh\n{body}\n")
        (fake / name).chmod(0o755)
    env = {**os.environ, "PATH": f"{fake}:{os.environ['PATH']}", "RUNNER_TEMP": str(tmp_path / "run"),
           "VPS_HOST": "203.0.113.10", "VPS_USER": "ubuntu", "VPS_PORT": "", "VPS_KNOWN_HOSTS": "",
           "VPS_SSH_KEY": key.read_text()}
    (tmp_path / "run").mkdir()
    r = subprocess.run(["bash", "-e", "-c", _connect_script()], cwd=ROOT, env=env, capture_output=True, text=True)
    out = r.stdout + r.stderr
    assert r.returncode == 1 and "::error::The VPS refused the key" in out
    line = next(x for x in out.splitlines() if x.startswith("mkdir -p ~/.ssh"))
    for secret in key.read_text().splitlines()[1:-1]:
        assert secret not in out

    # خط را واقعاً «روی سرور» اجرا کن: همان کلید باید مجاز شود
    home = tmp_path / "home"
    home.mkdir()
    subprocess.run(["bash", "-c", line], env={**os.environ, "HOME": str(home)}, check=True)
    auth = home / ".ssh/authorized_keys"
    assert auth.read_text().split()[:2] == Path(f"{key}.pub").read_text().split()[:2]
    assert oct(auth.stat().st_mode)[-3:] == "600"

    # کدِ سرور: روی همان سرور «SAME» و روی سرورِ دیگر «DIFFERENT»؛ خودِ هویتِ سرور در لاگِ عمومی نیاید
    assert host_pub.read_text().split()[1] not in out
    check = next(x for x in out.splitlines() if x.startswith("f=/etc/ssh"))
    for pub, want in ((host_pub, "SAME SERVER"), (Path(f"{key}.pub"), "DIFFERENT SERVER"),
                      (tmp_path / "missing", "NOT THE VPS")):
        cmd = check.replace("/etc/ssh/ssh_host_ed25519_key.pub", str(pub))
        assert subprocess.run(["bash", "-c", cmd], capture_output=True, text=True).stdout.startswith(want)
