"""RepoLens örneği. Python 3.11 ile python examples/repo_stats.py çalıştırın."""
from collections import Counter
from pathlib import Path
from subprocess import check_output


def summarize(paths):
    return Counter(Path(p).suffix.lower() or '(uzantısız)' for p in paths if p)


if __name__ == '__main__':
    paths = check_output(['git', 'ls-files', '-z']).decode('utf-8', 'replace').split('\0')
    for suffix, count in summarize(paths).most_common():
        print(f'{suffix}: {count}')
