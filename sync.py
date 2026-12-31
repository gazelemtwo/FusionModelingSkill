"""One-way install from a reviewed checkout. Existing installs are backed up."""
from pathlib import Path
import argparse, os, shutil, tempfile

def sync(root, home):
    src = root / 'fusion-modeling'
    dst = home / 'skills' / src.name
    if dst.is_symlink() or (dst.exists() and not dst.is_dir()):
        raise ValueError('Check install path')
    if not (src / 'SKILL.md').is_file() or any(p.is_symlink() for p in src.rglob('*')):
        raise ValueError('Invalid source')
    dst.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=home) as tmp:
        stage = Path(tmp) / src.name
        shutil.copytree(src, stage, ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        backup = None
        if dst.exists():
            backups = home / 'skill-backups'
            backups.mkdir(exist_ok=True)
            backup = Path(tempfile.mkdtemp(dir=backups)) / src.name
            dst.rename(backup)
            print('Backup', backup)
        try:
            stage.rename(dst)
        except OSError:
            if backup:
                backup.rename(dst)
            raise
    print('Installed', dst)

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--home',type=Path,default=Path(os.getenv('CODEX_HOME') or Path.home()/'.codex'))
    sync(Path(__file__).resolve().parent,p.parse_args().home.resolve())
