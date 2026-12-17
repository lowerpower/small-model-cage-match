#!/usr/bin/env python3
"""Small model cage match: 12 coding problems, two tries each, graded by tests the model never sees.

  cagematch.py selftest                      check the grader: every reference solution must pass
  cagematch.py grade [--set match]           grade saved answers (no GPU needed)
  cagematch.py report [--set match]          print the scoreboard
  cagematch.py run MODEL [--set mine]        start llama-server for a model in models.json and collect its answers
  cagematch.py run MODEL --url URL           the same, against any OpenAI-compatible server that is already running

Standard library only. Grading needs Docker, because it runs code that a model wrote.
"""
import argparse, ast, builtins, concurrent.futures, dis, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "cagematch-grader"
TASKS = {t["id"]: t for t in json.load(open(os.path.join(HERE, "tasks", "tasks.json")))}

# The settings of the original match. A model in models.json can change the sampling ("sampling": {"top_k": 64}) if its makers say so.
CONTEXT, MAX_TOKENS = 65536, 50000
SAMPLING = dict(temperature=1.0, top_p=0.95, top_k=20, min_p=0.0)


def task_file(task, name):
    ext = "py" if task["lang"] == "python" else "c"
    path = os.path.join(HERE, "tasks", task["dir"], name if "." in name else f"{name}.{ext}")
    with open(path, encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------- getting the code out of an answer

def join_pieces(code, blocks):
    """Put a Python answer back together if its main block needs names that only its other blocks define.

    Only blocks with functions, classes or imports count as pieces, not one-line illustrations."""
    def names(src):
        needs, makes, todo = set(), set(), [compile(src, "answer", "exec")]
        while todo:
            co = todo.pop()
            for op in dis.get_instructions(co):
                if op.opname in ("LOAD_GLOBAL", "LOAD_NAME"):
                    needs.add(op.argval)
                elif op.opname == "STORE_NAME" and co.co_name == "<module>":
                    makes.add(op.argval)
            todo += [x for x in co.co_consts if hasattr(x, "co_code")]
        return needs - makes - set(dir(builtins)) - {"__name__", "__file__", "__doc__"}, makes
    parsed = []
    for b in blocks:
        try:
            if b != code and not any(isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom)) for n in ast.parse(b).body):
                continue
            parsed.append((b, *names(b)))
        except (SyntaxError, ValueError):
            pass
    missing = next((needs for b, needs, _ in parsed if b == code), set())
    if not any(missing & makes for b, _, makes in parsed if b != code):
        return code
    whole = "\n\n".join([b for b, _, _ in parsed if b != code] + [code])
    future = re.findall(r"^from __future__ import .*$", whole, re.M)
    return "\n".join(future) + "\n" + re.sub(r"^from __future__ import .*$", "", whole, flags=re.M)


def extract(answer, task):
    """The code block that defines what was asked for.

    If several blocks do, the last one counts (models often correct themselves), ignoring short outlines. If that block
    uses names that only other blocks define, the answer was written in pieces, so the pieces are joined.
    Python: only imports, definitions and assignments are kept, so a model's own demo or self-test lines can't fail it.
    C: if the answer leaves out a struct that the prompt already showed, it is put back.
    """
    blocks = [code for _, code in re.findall(r"```([\w+-]*)[^\n]*\n(.*?)```", answer, re.S)] or [answer]
    if task["lang"] == "python":
        wanted = [re.compile(r"^(?:def|class)\s+" + n + r"\b", re.M) for n in task["defines"]]
    else:
        wanted = [re.compile(r"\b" + n + r"\s*\([^;{]*\)\s*\{") for n in task["defines"]]
    complete = [b for b in blocks if all(w.search(b) for w in wanted)]
    full = [b for b in complete if len(b) * 2 >= max(map(len, complete))]
    code = full[-1] if full else max(blocks, key=len)
    if task["lang"] == "python" and len(blocks) > 1:
        code = join_pieces(code, blocks)
    if task["lang"] == "python":
        try:
            tree = ast.parse(code)
        except SyntaxError:
            return code                      # graded as it is, and it will fail
        keep = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Assign, ast.AnnAssign, ast.Try)
        is_main = lambda n: isinstance(n, ast.If) and "__name__" in ast.unparse(n.test)
        tree.body = [n for n in tree.body if isinstance(n, keep) or (isinstance(n, ast.If) and not is_main(n))]
        return ast.unparse(tree)
    given = task.get("given")
    if given and not re.search(r"\}\s*" + given["type"] + r"\s*;", code):
        code = "#include <stddef.h>\n#include <stdint.h>\n" + given["code"] + "\n" + code
    return code


# ---------------------------------------------------------------- grading, in a sandbox

def need_docker():
    if not shutil.which("docker"):
        sys.exit("Grading needs Docker: it runs code that a model wrote. See the README.")
    if subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode != 0:
        print("building the grader image (once)...", flush=True)
        if subprocess.run(["docker", "build", "-q", "-t", IMAGE, os.path.join(HERE, "grader")]).returncode != 0:
            sys.exit("docker build failed")


def grade_code(code, task):
    """Run one solution against its test. No network, read-only, no privileges, limited memory, processes and time."""
    work = tempfile.mkdtemp(prefix="cagematch_")
    os.chmod(work, 0o755)
    if task["lang"] == "python":
        name, text = "t.py", code + "\n\n" + task_file(task, "test") + '\nprint("PASS")\n'
        cmd = "python3 -I /w/t.py"
    else:
        name, text = "t.c", code + "\n\n" + task_file(task, "test")
        cmd = "gcc -std=c99 -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -o /tmp/t /w/t.c && /tmp/t"
    with open(os.path.join(work, name), "w", encoding="utf-8") as f:
        f.write(text)
    box = os.path.basename(work)
    args = ["docker", "run", "--rm", "--name", box, "--network", "none", "--read-only", "--tmpfs", "/tmp:exec,size=256m",
            "--cap-drop", "ALL", "--security-opt", "no-new-privileges", "--memory", "2g", "--cpus", "2", "--pids-limit", "128",
            "--user", "65534:65534", "-v", work + ":/w:ro", IMAGE, "sh", "-c", cmd]
    try:
        r = subprocess.run(args, capture_output=True, text=True, errors="replace", timeout=90)
        ok = r.returncode == 0 and r.stdout.strip().endswith("PASS")
        return ok, "" if ok else (r.stderr.strip() or r.stdout.strip())[-600:]
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", box], capture_output=True)
        return False, "timed out after 90 seconds"
    finally:
        shutil.rmtree(work, ignore_errors=True)


def cmd_selftest(_):
    need_docker()
    bad = 0
    for t in TASKS.values():
        ok, err = grade_code(task_file(t, "reference"), t)
        bad += not ok
        print(("pass  " if ok else "FAIL  ") + t["title"] + ("" if ok else "\n" + err), flush=True)
    print("\nThe grader works." if not bad else f"\n{bad} reference solutions failed: fix this before you trust any score.")
    return 1 if bad else 0


def answers(set_name, models=None):
    root = os.path.join(HERE, "answers", set_name)
    if not os.path.isdir(root):
        sys.exit(f"no answers in answers/{set_name}")
    for m in sorted(os.listdir(root)):
        if models and m not in models:
            continue
        for f in sorted(os.listdir(os.path.join(root, m))):
            if f.endswith(".json"):
                with open(os.path.join(root, m, f), encoding="utf-8") as fh:
                    yield json.load(fh)


def results_path(set_name):
    return os.path.join(HERE, "results", set_name + ".json")


def cmd_grade(a):
    need_docker()
    todo = list(answers(a.set, a.models))

    def one(x):
        ok, err = grade_code(extract(x["answer"], TASKS[x["task"]]), TASKS[x["task"]])
        return dict(model=x["model"], task=x["task"], **{"try": x["try"]}, passed=ok, finish_reason=x["finish_reason"],
                    completion_tokens=x["completion_tokens"], seconds=x["seconds"], error=err)

    print(f"grading {len(todo)} answers...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as ex:
        rows = list(ex.map(one, todo))
    if a.models and os.path.exists(results_path(a.set)):      # keep the other models' rows
        with open(results_path(a.set)) as f:
            rows += [r for r in json.load(f) if r["model"] not in a.models]
    rows.sort(key=lambda r: (r["model"], list(TASKS).index(r["task"]), r["try"]))
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(results_path(a.set), "w") as f:
        json.dump(rows, f, indent=1)
        f.write("\n")
    return cmd_report(a)


def cmd_report(a):
    try:
        with open(results_path(a.set)) as f:
            rows = json.load(f)
    except FileNotFoundError:
        sys.exit(f"no results for '{a.set}' yet: run 'cagematch.py grade --set {a.set}'")
    models = sorted({r["model"] for r in rows}, key=lambda m: -sum(r["passed"] for r in rows if r["model"] == m))
    w = max(len(m) for m in models) + 2
    print(f"\n{'model':{w}}{'solved':>9}{'Python':>9}{'C':>6}{'tokens':>10}{'minutes':>9}{'min/solved':>12}")
    for m in models:
        r = [x for x in rows if x["model"] == m]
        s = [x for x in r if x["passed"]]
        c = [x for x in r if TASKS[x["task"]]["lang"] == "c"]
        mins = sum(x["seconds"] for x in r) / 60
        sc = sum(x["passed"] for x in c)
        print(f"{m:{w}}{f'{len(s)}/{len(r)}':>9}{f'{len(s) - sc}/{len(r) - len(c)}':>9}{f'{sc}/{len(c)}':>6}"
              f"{sum(x['completion_tokens'] for x in r):>10,}{mins:>9.1f}{(mins / len(s) if s else 0):>12.1f}")
    print(f"\n{'':18}" + "".join(f"{m:^{w}}" for m in models) + "  (P pass, F fail, one letter per try)")
    for t in TASKS.values():
        cells = ["".join("P" if x["passed"] else "F" for x in rows if x["model"] == m and x["task"] == t["id"]) for m in models]
        print(f"{t['title']:18}" + "".join(f"{c:^{w}}" for c in cells))
    cut = [f"{x['model']} {x['task']} try {x['try']}" for x in rows if x["finish_reason"] == "length"]
    if cut:
        print("\nhit the token limit (counts as a fail): " + ", ".join(cut))
    return 0


# ---------------------------------------------------------------- running a model

def start_server(cfg, a):
    exe = a.server or os.environ.get("LLAMA_SERVER") or shutil.which("llama-server")
    if not exe:
        sys.exit("llama-server not found: give --server PATH or set LLAMA_SERVER")
    path = lambda p: os.path.expanduser(p if os.path.isabs(os.path.expanduser(p)) else os.path.join(HERE, p))
    for p in (cfg["gguf"], cfg.get("ngram")):
        if p and not os.path.exists(path(p)):
            sys.exit(f"missing {p}: run ./download.sh {a.model}, or fix the path in models.json")
    args = [exe, "-m", path(cfg["gguf"])]
    if cfg.get("ngram"):
        args += ["--ple", path(cfg["ngram"])]
    args += ["-ngl", "999", "-fa", "on", "--jinja", "-c", str(CONTEXT), "-np", "1", "-ctk", "q8_0", "-ctv", "q8_0",
             "--host", "127.0.0.1", "--port", str(a.port)] + cfg.get("args", [])
    if a.mtp:
        args += ["--spec-type", "draft-mtp", "--spec-draft-n-max", "3"]
    log_path = os.path.join(tempfile.gettempdir(), f"cagematch_{a.model}.log")
    print("starting:", " ".join(args), "\nserver log:", log_path, flush=True)
    log = open(log_path, "w")
    proc = subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT)
    for _ in range(600):
        if proc.poll() is not None:
            sys.exit(f"llama-server stopped (exit {proc.returncode}): see {log_path}")
        try:
            if b"ok" in urllib.request.urlopen(f"http://127.0.0.1:{a.port}/health", timeout=2).read():
                return proc
        except OSError:
            pass
        time.sleep(1)
    proc.kill()
    sys.exit(f"llama-server was not ready after 10 minutes: see {log_path}")


def ask(base, api_model, prompt, seed, local, sampling, template):
    body = dict(messages=[dict(role="user", content=prompt)], seed=seed, max_tokens=MAX_TOKENS, **sampling)
    if api_model:
        body["model"] = api_model
    if template:
        body["chat_template_kwargs"] = template   # e.g. {"reasoning_effort": "high"}
    if local:
        body["cache_prompt"] = False         # every answer starts cold
    headers = {"Content-Type": "application/json"}
    if os.environ.get("OPENAI_API_KEY") and not local:
        headers["Authorization"] = "Bearer " + os.environ["OPENAI_API_KEY"]
    t0 = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(base + "/chat/completions", json.dumps(body).encode(), headers), timeout=7200) as r:
            return json.load(r), time.time() - t0
    except urllib.error.HTTPError as e:
        sys.exit(f"the server answered {e.code}: {e.read().decode(errors='replace')[:500]}")


def cmd_run(a):
    with open(os.path.join(HERE, "models.json")) as f:
        models = json.load(f)
    if not a.url and a.model not in models:
        sys.exit(f"'{a.model}' is not in models.json (it has: {', '.join(models)})")
    if not re.fullmatch(r"[\w.-]+", a.model) or not re.fullmatch(r"[\w.-]+", a.set):
        sys.exit("model and set names may use only letters, digits, '.', '_' and '-'")
    unknown = [t for t in a.task or [] if t not in TASKS]
    if unknown:
        sys.exit(f"unknown task {unknown[0]} (there are: {', '.join(TASKS)})")
    if a.set in ("match", "mtp-on") and not a.overwrite_original:
        sys.exit("that set holds the original answers: pick another --set name")
    out = os.path.join(HERE, "answers", a.set, a.model)
    os.makedirs(out, exist_ok=True)
    todo = [(t, n) for n in range(1, a.tries + 1) for t in (a.task or TASKS) if not os.path.exists(os.path.join(out, f"{t}__{n}.json"))]
    if not todo:
        print("nothing to do: those answers are already saved in", os.path.relpath(out, HERE))
        return 0
    sampling = {**SAMPLING, **models.get(a.model, {}).get("sampling", {})}
    proc = None if a.url else start_server(models[a.model], a)
    base = a.url.rstrip("/") if a.url else f"http://127.0.0.1:{a.port}/v1"
    try:
        for k, (t, n) in enumerate(todo, 1):
            j, secs = ask(base, a.api_model, task_file(TASKS[t], "prompt.txt"), n, not a.url, sampling, models.get(a.model, {}).get("template"))
            c, u = j["choices"][0], j.get("usage") or {}
            tokens = u.get("completion_tokens", 0)
            rec = dict(model=a.model, gguf=os.path.basename(str(j.get("model", ""))), engine=str(j.get("system_fingerprint") or ""),
                       task=t, **{"try": n}, seed=n, finish_reason=c.get("finish_reason"), prompt_tokens=u.get("prompt_tokens", 0),
                       completion_tokens=tokens, seconds=round(secs, 1),
                       tokens_per_second=round((j.get("timings") or {}).get("predicted_per_second") or tokens / max(secs, .001), 1),
                       answer=c["message"].get("content") or "",
                       reasoning=c["message"].get("reasoning_content") or c["message"].get("reasoning") or "")
            path = os.path.join(out, f"{t}__{n}.json")
            with open(path + ".part", "w", encoding="utf-8") as f:
                json.dump(rec, f, indent=1, ensure_ascii=False)
            os.replace(path + ".part", path)
            print(f"{k}/{len(todo)}  {TASKS[t]['title']}, try {n}: {tokens:,} tokens, {secs:.0f} s, {rec['finish_reason']}", flush=True)
    finally:
        if proc:
            proc.terminate()
            try:
                proc.wait(30)
            except subprocess.TimeoutExpired:
                proc.kill()
    print(f"\nsaved. Now grade them:  ./cagematch.py grade --set {a.set}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("selftest", help="check the grader with the reference solutions").set_defaults(fn=cmd_selftest)
    g = s.add_parser("grade", help="grade saved answers")
    g.add_argument("models", nargs="*", help="only these models (default: all in the set)")
    g.add_argument("--set", default="match", help="folder under answers/ (default: match)")
    g.add_argument("--jobs", type=int, default=4)
    g.set_defaults(fn=cmd_grade)
    r = s.add_parser("report", help="print the scoreboard of a graded set")
    r.add_argument("--set", default="match")
    r.set_defaults(fn=cmd_report)
    r = s.add_parser("run", help="collect a model's answers")
    r.add_argument("model", help="a name from models.json, or any name with --url")
    r.add_argument("--set", default="mine", help="where to save: answers/SET/MODEL (default: mine)")
    r.add_argument("--tries", type=int, default=2)
    r.add_argument("--task", action="append", help="only this task (repeat for more)")
    r.add_argument("--mtp", action="store_true", help="turn on MTP speculative decoding")
    r.add_argument("--server", help="path to llama-server (or set LLAMA_SERVER)")
    r.add_argument("--port", type=int, default=8099)
    r.add_argument("--url", help="use a running OpenAI-compatible server, e.g. http://127.0.0.1:1234/v1")
    r.add_argument("--api-model", help="the model name to send with --url")
    r.add_argument("--overwrite-original", action="store_true", help=argparse.SUPPRESS)
    r.set_defaults(fn=cmd_run)
    a = p.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
