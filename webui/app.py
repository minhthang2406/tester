"""Giao diện web cho bộ quy trình QA (gọi Gemini CLI ở backend).

Làm việc trực tiếp trên thư mục claude_docs/tcg (đúng như bộ skills quy định).
Chạy:  python app.py   (Mac / Windows)
"""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import uuid
import webbrowser
from pathlib import Path

from flask import Flask, abort, jsonify, request, send_file, send_from_directory
from werkzeug.utils import secure_filename

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent                       # workspace chứa GEMINI.md, .agents, claude_docs
PROJECT = "tcg"
PDIR = ROOT / "claude_docs" / PROJECT
DOC_DIR = PDIR / "doc"                   # tài liệu đầu vào (tcg-read-doc đọc toàn bộ)
TEMP_DIR = PDIR / "temp"                 # template (tcg-read-template đọc toàn bộ)
CONFIG_FILE = BASE / "config.json"
DEFAULT_CONFIG = {"cli": "agy", "extra_args": ["--dangerously-skip-permissions"], "port": 5055, "timeout_sec": 3600}

# Khi upload vào folder -> file phân tích sinh ra từ folder đó bị đưa vào archive/ để buộc đọc lại
DERIVED = {"doc": ["tailieu.md"], "temp": ["template.md"]}

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024 * 1024
JOBS = {}
LOCK = threading.Lock()


def load_config():
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_FILE.exists():
        cfg.update(json.loads(CONFIG_FILE.read_text(encoding="utf-8")))
    return cfg


def ensure_dirs():
    for d in (DOC_DIR, TEMP_DIR, PDIR / "images"):
        d.mkdir(parents=True, exist_ok=True)


def safe_file(rel):
    f = (PDIR / rel).resolve()
    if PDIR.resolve() not in f.parents or not f.is_file():
        abort(404)
    return f


def archive(path):
    arc = PDIR / "archive"
    arc.mkdir(exist_ok=True)
    shutil.move(str(path), str(arc / f"{int(time.time())}_{path.name}"))


def list_files():
    out = []
    for f in sorted(PDIR.rglob("*")):
        if not f.is_file() or f.name.startswith("."):
            continue
        parts = f.relative_to(PDIR).parts
        if parts[0] in ("archive", "preview", "images_generated") or "preview" in parts or f.suffix == ".py":
            continue
        st = f.stat()
        out.append({"path": f.relative_to(PDIR).as_posix(), "size": st.st_size, "mtime": st.st_mtime})
    return out


# ---------------- Skills ----------------
SKILL_DIRS = [ROOT / ".agents" / "skills", ROOT / ".gemini" / "skills"]
COMMAND_DIRS = [ROOT / ".gemini" / "commands"]


def parse_front(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def scan_tasks():
    """Quét skill (SKILL.md) và custom command (.toml) hiện có trong workspace."""
    tasks = {}
    for d in SKILL_DIRS:
        if d.is_dir():
            for sk in sorted(d.glob("*/SKILL.md")):
                text = sk.read_text(encoding="utf-8", errors="replace")
                meta = parse_front(text)
                n = meta.get("name") or sk.parent.name
                tasks[n] = {"name": n, "description": meta.get("description", ""), "kind": "skill",
                            "uses_args": "{{args}}" in text}
    for d in COMMAND_DIRS:
        if d.is_dir():
            for t in sorted(d.rglob("*.toml")):
                n = t.relative_to(d).with_suffix("").as_posix().replace("/", ":")
                text = t.read_text(encoding="utf-8", errors="replace")
                m = re.search(r'^description\s*=\s*["\'](.*?)["\']', text, re.M)
                tasks.setdefault(n, {"name": n, "description": m.group(1) if m else "", "kind": "command",
                                     "uses_args": "{{args}}" in text})
    return tasks


# ---------------- Prompt ----------------
def build_prompt(phase, task, user_text, images_only=False):
    rel = f"claude_docs/{PROJECT}"
    if phase == "oneshot":
        return (f"Làm việc trong thư mục {rel}/ (đường dẫn tính từ workspace hiện tại). Trả lời bằng tiếng Việt.\n"
                f"/one-shot {user_text}".rstrip() +
                "\nChạy trọn workflow one-shot, KHÔNG hỏi lại người dùng, kết quả cuối cùng là slide_full.pptx.")
    t = scan_tasks().get(task)
    skill = ""
    if t:
        skill = f"/{task}" + (f" {PROJECT}" if t["uses_args"] else "")
    head = f"Làm việc trong thư mục {rel}/ (đường dẫn tính từ workspace hiện tại). Trả lời bằng tiếng Việt.\n"
    job = f"Tác vụ: {skill}\n" if skill else "Tác vụ: theo yêu cầu bên dưới.\n"
    if user_text:
        job += f"Yêu cầu của người dùng: {user_text}\n"
    if phase == "plan" and images_only:
        return head + job + (
            f"\nCHẾ ĐỘ CHỈ CHÈN ẢNH: {rel}/slide_full.pptx đã đủ nội dung, chỉ chưa có ảnh. "
            "KHÔNG chạy lại tcg-read-doc, tcg-read-template, tcg-create-slide và KHÔNG thay đổi nội dung chữ của slide.\n"
            f"GIAI ĐOẠN 1 - LẬP PHƯƠNG ÁN: Phân tích ảnh trong {rel}/images/, đối chiếu với từng slide, "
            f"ghi bảng (Tên file ảnh | Mô tả | Slide tương ứng | Đề xuất vị trí/bố cục chèn) vào {rel}/plan.md. "
            "TUYỆT ĐỐI KHÔNG sửa slide_full.pptx ở giai đoạn này. Không hỏi lại, người dùng sẽ duyệt plan.md trên giao diện web."
        )
    if phase == "plan":
        return head + job + (
            f"\nGIAI ĐOẠN 1 - LẬP PHƯƠNG ÁN: Chỉ phân tích và ghi phương án chi tiết vào file {rel}/plan.md. "
            "TUYỆT ĐỐI KHÔNG tạo file kết quả cuối cùng (pptx/xlsx/...). Không hỏi lại người dùng, "
            "người dùng sẽ duyệt plan.md trên giao diện web."
        )
    return head + job + (
        f"\nGIAI ĐOẠN 2 - THỰC HIỆN: Người dùng đã duyệt phương án trong {rel}/plan.md. "
        "Hãy thực hiện đúng phương án đó (kể cả chỉnh sửa người dùng đã ghi trong plan.md) và tạo file kết quả cuối cùng "
        f"trong {rel}/. Không cần chờ xác nhận thêm."
    )


# ---------------- Job runner ----------------
def run_job(job_id, cmd, prompt, cwd, timeout):
    job = JOBS[job_id]
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", NO_COLOR="1", FORCE_COLOR="0",
               GEMINI_CLI_TRUST_WORKSPACE="true")
    try:
        proc = subprocess.Popen(
            cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
        )
        job["proc"] = proc
        start = time.time()

        def killer():
            while proc.poll() is None:
                if time.time() - start > timeout or job.get("cancel"):
                    proc.kill()
                    return
                time.sleep(1)

        threading.Thread(target=killer, daemon=True).start()
        for line in proc.stdout:
            job["log"] += line
        proc.wait()
        job["code"] = proc.returncode
        job["status"] = "cancelled" if job.get("cancel") else ("done" if proc.returncode == 0 else "error")
    except FileNotFoundError:
        job["log"] += f"\n[LỖI] Không tìm thấy lệnh '{cmd[0]}'. Cài CLI và đăng nhập trước (xem README).\n"
        job["status"] = "error"
    except Exception as e:  # noqa
        job["log"] += f"\n[LỖI] {e}\n"
        job["status"] = "error"
    finally:
        job["proc"] = None
        job["end"] = time.time()


# ---------------- Routes ----------------
@app.get("/")
def index():
    return send_from_directory(BASE / "static", "index.html")


def detect_model(cfg):
    args = cfg.get("extra_args", [])
    for i, a in enumerate(args):
        if a in ("--model", "-m") and i + 1 < len(args):
            return args[i + 1]
        if a.startswith("--model="):
            return a.split("=", 1)[1]
    sf = Path.home() / ".gemini" / "settings.json"
    if sf.is_file():
        try:
            data = json.loads(sf.read_text(encoding="utf-8"))
            m = data.get("model")
            if isinstance(m, dict):
                return m.get("name") or "mặc định CLI"
            if isinstance(m, str) and m:
                return m
        except Exception:
            pass
    return "mặc định CLI"


@app.get("/api/status")
def status():
    cfg = load_config()
    exe = shutil.which(cfg["cli"])
    return jsonify(cli=cfg["cli"], cli_path=exe, cli_ok=bool(exe), model=detect_model(cfg), root=str(PDIR))


@app.get("/api/tasks")
def tasks_api():
    return jsonify(list(scan_tasks().values()))


@app.get("/api/files")
def files():
    ensure_dirs()
    return jsonify(list_files())


@app.post("/api/upload/<kind>")
def upload(kind):
    """kind = doc (tài liệu -> doc/) hoặc temp (template -> temp/). Cho phép nhiều file."""
    if kind not in ("doc", "temp"):
        abort(400)
    ensure_dirs()
    dest_dir = DOC_DIR if kind == "doc" else TEMP_DIR
    saved = []
    for f in request.files.getlist("files"):
        name = secure_filename(f.filename) or f.filename
        if not name:
            continue
        dest = dest_dir / name
        if dest.exists():
            archive(dest)
        f.save(dest)
        saved.append(name)
    invalidated = []
    if saved:
        for d in DERIVED[kind]:
            dd = PDIR / d
            if dd.exists():
                archive(dd)
                invalidated.append(d)
    return jsonify(saved=saved, invalidated=invalidated)


@app.post("/api/upload-slide")
def upload_slide():
    """Tải slide_full.pptx có sẵn (chưa chèn ảnh) -> claude_docs/tcg/slide_full.pptx (ghi đè)."""
    ensure_dirs()
    f = request.files.get("file")
    if not f or not (f.filename or "").lower().endswith(".pptx"):
        abort(400, "Chỉ nhận file .pptx")
    f.save(PDIR / "slide_full.pptx")
    return jsonify(ok=True)


@app.get("/api/images-state")
def images_state():
    ensure_dirs()
    n = sum(1 for x in (PDIR / "images").rglob("*") if x.is_file() and x.suffix.lower() in IMG_EXT)
    return jsonify(slide=(PDIR / "slide_full.pptx").is_file(), images=n)


IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".tif", ".tiff", ".heic"}


@app.post("/api/upload-images")
def upload_images():
    """Nhận ảnh / folder ảnh (giữ cấu trúc thư mục) -> claude_docs/tcg/images/."""
    ensure_dirs()
    img_dir = (PDIR / "images").resolve()
    files = request.files.getlist("files")
    paths = request.form.getlist("paths")
    saved, skipped = [], []
    for i, f in enumerate(files):
        rel = paths[i] if i < len(paths) and paths[i] else f.filename
        parts = [secure_filename(p) for p in (rel or "").replace("\\", "/").split("/") if p not in ("", ".", "..")]
        parts = [p for p in parts if p]
        if not parts:
            continue
        if Path(parts[-1]).suffix.lower() not in IMG_EXT:
            skipped.append("/".join(parts))
            continue
        dest = img_dir.joinpath(*parts)
        if img_dir not in dest.resolve().parents:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            archive(dest)
        f.save(dest)
        saved.append("/".join(parts))
    return jsonify(saved=saved, skipped=skipped)


RESULT_FILES = ["tailieu.md", "template.md", "slide_full.pptx", "plan.md"]


@app.post("/api/reset")
def reset():
    """Xóa sạch để tạo lượt mới: nội dung doc/, temp/, images/, images_generated/ + file sinh ra từ skill."""
    with LOCK:
        if any(j["status"] == "running" for j in JOBS.values()):
            abort(409, "Đang có tác vụ chạy, hãy dừng trước khi xóa")
        ensure_dirs()
        deleted = 0
        gen = PDIR / "images_generated"
        gen.mkdir(exist_ok=True)
        arc = PDIR / "archive"
        arc.mkdir(exist_ok=True)
        for d in (DOC_DIR, TEMP_DIR, PDIR / "images", gen, arc):
            for item in d.iterdir():  # giữ lại chính thư mục, xóa nội dung bên trong
                if item.is_dir() and not item.is_symlink():
                    shutil.rmtree(item)
                else:
                    item.unlink()
                deleted += 1
        for name in RESULT_FILES:
            f = PDIR / name
            if f.is_file():
                f.unlink()
                deleted += 1
    return jsonify(ok=True, deleted=deleted)


@app.get("/api/download")
def download():
    return send_file(safe_file(request.args.get("path", "")), as_attachment=True)


@app.delete("/api/file")
def delete_file():
    safe_file(request.args.get("path", "")).unlink()
    return jsonify(ok=True)


@app.get("/api/plan")
def get_plan():
    f = PDIR / "plan.md"
    return jsonify(exists=f.exists(), text=f.read_text(encoding="utf-8") if f.exists() else "")


@app.put("/api/plan")
def put_plan():
    ensure_dirs()
    (PDIR / "plan.md").write_text((request.json or {}).get("text", ""), encoding="utf-8")
    return jsonify(ok=True)


@app.post("/api/run")
def run():
    ensure_dirs()
    body = request.json or {}
    phase = body.get("phase", "plan")
    if phase not in ("plan", "execute", "oneshot"):
        abort(400)
    with LOCK:
        if any(j["status"] == "running" for j in JOBS.values()):
            abort(409, "Đang có tác vụ chạy")
        cfg = load_config()
        if body.get("images_only"):
            st = (PDIR / "slide_full.pptx").is_file()
            n = sum(1 for x in (PDIR / "images").rglob("*") if x.is_file() and x.suffix.lower() in IMG_EXT)
            if not st or not n:
                abort(400, "Cần có slide_full.pptx và ít nhất 1 ảnh trong images/")
        prompt = build_prompt(phase, body.get("task", "free"), body.get("text", "").strip(), bool(body.get("images_only")))
        exe = shutil.which(cfg["cli"]) or cfg["cli"]
        cmd = [exe, "-p", prompt] + list(cfg.get("extra_args", []))
        jid = uuid.uuid4().hex[:8]
        JOBS[jid] = {"id": jid, "phase": phase, "status": "running",
                     "log": "", "start": time.time(), "code": None, "proc": None}
        threading.Thread(target=run_job, args=(jid, cmd, prompt, str(ROOT), cfg["timeout_sec"]), daemon=True).start()
    return jsonify(job=jid)


@app.get("/api/jobs/<jid>")
def job_info(jid):
    j = JOBS.get(jid) or abort(404)
    off = int(request.args.get("offset", 0))
    return jsonify(status=j["status"], code=j["code"], log=j["log"][off:], offset=len(j["log"]), phase=j["phase"])


@app.post("/api/jobs/<jid>/cancel")
def job_cancel(jid):
    j = JOBS.get(jid) or abort(404)
    j["cancel"] = True
    return jsonify(ok=True)


@app.get("/api/active-job")
def active_job():
    for j in JOBS.values():
        if j["status"] == "running":
            return jsonify(job=j["id"])
    return jsonify(job=None)


if __name__ == "__main__":
    cfg = load_config()
    port = int(cfg["port"])
    ensure_dirs()
    if "--no-browser" not in sys.argv:
        threading.Timer(1.2, lambda: webbrowser.open(f"http://127.0.0.1:{port}")).start()
    print(f"Giao diện: http://127.0.0.1:{port}  (Ctrl+C để dừng)")
    app.run(host="127.0.0.1", port=port, threaded=True)
