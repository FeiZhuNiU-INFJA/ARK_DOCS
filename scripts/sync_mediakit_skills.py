"""将官方 mediakit-cli 的整个 skills/ 同步为本地只读参考，并记录来源版本。"""
import shutil
import subprocess
import tempfile
from pathlib import Path

URL = "https://github.com/volcengine/mediakit-cli.git"
ROOT = Path(__file__).resolve().parents[1] / "ai-mediakit"


def sync():
    with tempfile.TemporaryDirectory() as tmp:
        upstream = Path(tmp) / "repo"
        subprocess.run(["git", "clone", "--quiet", "--depth=1", URL, upstream], check=True)
        src = upstream / "skills"
        if not list(src.glob("byted-mediakit-*/SKILL.md")):
            raise RuntimeError("上游没有 MediaKit Skill，保留本地快照")
        rev = subprocess.check_output(["git", "-C", upstream, "rev-parse", "HEAD"], text=True).strip()
        dst = ROOT / "skills"
        files = {p.relative_to(src) for p in src.rglob("*") if p.is_file()}
        for rel in sorted(files):
            target = dst / rel
            if not target.is_file() or target.read_bytes() != (src / rel).read_bytes():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src / rel, target)
        for extra in sorted(dst.rglob("*"), reverse=True):
            if extra.is_dir():
                if not any(extra.iterdir()):
                    extra.rmdir()
            elif extra.relative_to(dst) not in files:
                extra.unlink()
        stamp = ROOT / "skills-revision.txt"
        source = f"https://github.com/volcengine/mediakit-cli/tree/{rev}/skills\n"
        if not stamp.exists() or stamp.read_text() != source:
            stamp.write_text(source)
        print(f"{rev}: {len(list(src.glob('*/SKILL.md')))} 个 Skills，{len(files)} 个文件")


if __name__ == "__main__":
    sync()
