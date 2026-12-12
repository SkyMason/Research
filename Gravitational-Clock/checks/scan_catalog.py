"""Optional read-only check of a pinned public literature catalog. Never extracts code."""
import argparse
import hashlib
import json
import pathlib
import re
import tarfile
import tempfile
import urllib.request

REV = "158b582baf8524c489f8025c42cd0e3f1e61ef6f"
REPO = "Okidoki9903/unsolved-science"
SEARCH = re.compile(
    rb"2611[.]34924|gravitational[- ]clock|causal[- ]diamond|quantiz(?:ation|ing) of gravity from the null"
    rb"|Chandrasekaran|null[- ]cone|algebraic quanti[zs]ation of gravity", re.I
)


def fetch(url, path):
    with urllib.request.urlopen(url, timeout=90) as src, path.open("xb") as dst:
        while chunk := src.read(1024 * 1024):
            dst.write(chunk)


def scan(tree, archive):
    documents = json.loads(tree.read_text())
    if documents["truncated"]:
        raise ValueError("API tree was truncated")
    files = {x["path"]: x["sha"] for x in documents["tree"] if x["type"] == "blob"}
    found = []
    count = len(files)
    with tarfile.open(archive, "r|gz") as source:
        for entry in source:
            if not entry.isfile():
                continue
            name = entry.name.split("/", 1)[1]
            blob = source.extractfile(entry).read()
            digest = hashlib.sha1(b"blob %d\0" % len(blob) + blob).hexdigest()
            if files.pop(name) != digest:
                raise ValueError(f"mismatch for {name}")
            for hit in SEARCH.finditer(blob):
                found.append([name, hit.group().decode("ascii")])
    if files:
        raise ValueError(f"{len(files)} missing blobs")
    return dict(repository=REPO, revision=REV, files=count, matches=sorted(found))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cmd = cli.add_mutually_exclusive_group(required=True)
    cmd.add_argument("--fetch", action="store_true", help="download GitHub tree and tarball")
    cmd.add_argument("--local", nargs=2, type=pathlib.Path, metavar=("TREE_JSON", "ARCHIVE_TGZ"))
    args = cli.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        if args.fetch:
            tree = pathlib.Path(directory, "tree.json")
            archive = pathlib.Path(directory, "catalog.tgz")
            fetch(f"https://api.github.com/repos/{REPO}/git/trees/{REV}?recursive=1", tree)
            fetch(f"https://codeload.github.com/{REPO}/tar.gz/{REV}", archive)
        else:
            tree, archive = args.local
        print(json.dumps(scan(tree, archive), indent=2))


if __name__ == "__main__":
    main()
