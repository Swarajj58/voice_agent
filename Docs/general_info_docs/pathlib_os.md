<!-- FILENAME: python_pathlib_os_cheatsheet.md -->
# Python pathlib & os Cheat Sheet (Production Ready)

> Simple language • Examples • Expected Output • Production safe

---

## 📁 PART 1 — `pathlib` (Modern, Recommended)

`pathlib` is object-oriented. Use it in new code.

```python
from pathlib import Path
```

### 1. Get current / home directory
```python
print(Path.cwd())       # /home/user/project
print(Path.home())      # /home/user
```

### 2. Create a Path object
```python
p = Path("logs/app.log")
print(p)                # logs/app.log
```

### 3. Join paths (use `/` operator — clean & safe)
```python
base = Path("/var/log")
full = base / "myapp" / "error.log"
print(full)             # /var/log/myapp/error.log
```

### 4. Check existence
```python
Path("file.txt").exists()   # True / False
Path("file.txt").is_file()  # True if file
Path("logs").is_dir()       # True if directory
```

### 5. Create directory (production safe)
```python
Path("logs/2026").mkdir(parents=True, exist_ok=True)
# parents=True  -> creates missing parents
# exist_ok=True -> no error if already exists
```

### 6. Read / Write text (atomic-friendly)
```python
Path("config.txt").write_text("DEBUG=true")
data = Path("config.txt").read_text()
print(data)                 # DEBUG=true
```

### 7. Read / Write bytes (for images, binaries)
```python
Path("img.png").write_bytes(b"\x89PNG...")
raw = Path("img.png").read_bytes()
```

### 8. List files (glob / iterdir)
```python
# all .log files in current dir
for f in Path(".").glob("*.log"):
    print(f)                # app.log

# recursive
for f in Path(".").rglob("*.log"):
    print(f)
```

### 9. Path parts (name, stem, suffix, parent)
```python
p = Path("/var/log/app.log")
print(p.name)     # app.log
print(p.stem)     # app
print(p.suffix)   # .log
print(p.parent)   # /var/log
```

### 10. Change suffix
```python
p = Path("data.csv")
print(p.with_suffix(".json"))   # data.json
```

### 11. Rename / Move
```python
Path("old.txt").rename("new.txt")
```

### 12. Delete file
```python
Path("temp.txt").unlink(missing_ok=True)
# missing_ok=True -> no error if not present
```

### 13. Delete empty directory
```python
Path("empty_dir").rmdir()
```

### 14. Resolve to absolute path
```python
print(Path(".").resolve())   # /home/user/project
```

### 15. File size
```python
print(Path("file.txt").stat().st_size)   # 1024 (bytes)
```

---

## 📂 PART 2 — `os` (Legacy but still useful)

Use `os` for env vars, system calls, low-level ops.

```python
import os
```

### 1. Current directory
```python
print(os.getcwd())        # /home/user/project
```

### 2. List directory
```python
print(os.listdir("."))    # ['file.txt', 'logs']
```

### 3. Create directory
```python
os.mkdir("logs")                   # one level
os.makedirs("logs/2026/dec", exist_ok=True)  # nested, safe
```

### 4. Remove file / dir
```python
os.remove("temp.txt")
os.rmdir("empty_dir")
```

### 5. Rename / Move
```python
os.rename("old.txt", "new.txt")
```

### 6. Check existence
```python
os.path.exists("file.txt")   # True/False
os.path.isfile("file.txt")
os.path.isdir("logs")
```

### 7. Join paths safely (cross-platform)
```python
p = os.path.join("/var", "log", "app.log")
print(p)                     # /var/log/app.log
```

### 8. Get filename / dirname
```python
print(os.path.basename("/var/log/app.log"))  # app.log
print(os.path.dirname("/var/log/app.log"))   # /var/log
```

### 9. Environment variables (production critical)
```python
db = os.getenv("DB_URL", "sqlite://local.db")   # safe with default
os.environ["APP_ENV"] = "production"
```

### 10. Walk directory tree (recursive)
```python
for root, dirs, files in os.walk("logs"):
    for f in files:
        print(os.path.join(root, f))
```

### 11. CPU count (useful for workers)
```python
print(os.cpu_count())      # 8
```

### 12. Process ID
```python
print(os.getpid())         # 12345
```

---

## 🔀 PART 3 — Combined `os` + `pathlib` (Best Practice)

Mix both where each is strongest.

### Example 1: Safe log folder setup using env var
```python
import os
from pathlib import Path

LOG_DIR = Path(os.getenv("LOG_DIR", "/var/log/myapp"))
LOG_DIR.mkdir(parents=True, exist_ok=True)

log_file = LOG_DIR / f"app_{os.getpid()}.log"
log_file.write_text("started\n")
print(log_file)   # /var/log/myapp/app_12345.log
```

### Example 2: Rotate old logs (delete older than N days)
```python
import os, time
from pathlib import Path

LOG_DIR = Path("/var/log/myapp")
MAX_AGE = 7 * 86400  # 7 days in seconds
now = time.time()

for f in LOG_DIR.glob("*.log"):
    if now - f.stat().st_mtime > MAX_AGE:
        f.unlink(missing_ok=True)
        print(f"removed {f}")
```

### Example 3: Cross-platform config path
```python
import os
from pathlib import Path

if os.name == "nt":
    cfg = Path(os.environ["APPDATA"]) / "MyApp" / "config.json"
else:
    cfg = Path.home() / ".config" / "myapp" / "config.json"

cfg.parent.mkdir(parents=True, exist_ok=True)
cfg.write_text('{"debug": false}')
print(cfg)
```

### Example 4: Walk + pathlib filtering
```python
import os
from pathlib import Path

for root, _, files in os.walk("data"):
    for name in files:
        p = Path(root) / name
        if p.suffix == ".csv" and p.stat().st_size > 1024:
            print(p)
```

### Example 5: Production deployment bootstrap
```python
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent   # project root
DATA = BASE / "data"
LOGS = BASE / "logs"

for d in (DATA, LOGS):
    d.mkdir(parents=True, exist_ok=True)

ENV = os.getenv("APP_ENV", "development")
print(f"[{ENV}] ready at {BASE}")
```

---

## ✅ Quick Rule of Thumb

| Task | Use |
|------|-----|
| Build / manipulate paths | `pathlib` |
| Read / write files | `pathlib` |
| Env vars, PIDs, CPU | `os` |
| Recursive tree walk | `os.walk` (or `Path.rglob`) |
| Cross-platform paths | `pathlib` (auto handles `/` vs `\`) |

---

> 💡 **Production tip:** Always use `exist_ok=True`, `missing_ok=True`, and `Path.resolve()` to avoid race conditions and path-traversal bugs.