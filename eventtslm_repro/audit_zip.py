import collections
import hashlib
import sys
import zipfile

path = sys.argv[1]
depth = int(sys.argv[2]) if len(sys.argv) > 2 else 3

h = hashlib.sha256()
with open(path, "rb") as f:
    for chunk in iter(lambda: f.read(1 << 22), b""):
        h.update(chunk)
print("sha256", h.hexdigest())

z = zipfile.ZipFile(path)
infos = z.infolist()
files = [i for i in infos if not i.is_dir()]
print("entries", len(infos), "files", len(files), "bytes", sum(i.file_size for i in files))
print("create_system", collections.Counter(i.create_system for i in infos))
print("first entries", [i.filename for i in infos[:8]])

tree = collections.OrderedDict()
for i in files:
    key = "/".join(i.filename.split("/")[:depth])
    n, b = tree.get(key, (0, 0))
    tree[key] = (n + 1, b + i.file_size)
for k, (n, b) in tree.items():
    print(f"{n:8d} {b:14d}  {k}")

dates = sorted(i.date_time for i in files)
print("mtime range", dates[0], dates[-1])
