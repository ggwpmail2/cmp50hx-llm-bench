import argparse
import json
import os
import shutil
import subprocess
import sys
import time

B = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.expanduser("~/.cache/agentbench-work")
TASKS = ["shop", "ttlcache", "duration", "todo", "ratelimit", "tsfix", "legacy", "jobqueue"]


def sh(cmd, cwd, timeout=None, env=None):
    return subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True, timeout=timeout, env=env)


def usage(stdout):
    tok = {"input": 0, "output": 0, "reasoning": 0, "cache_read": 0}
    steps = tools = 0
    for ln in stdout.splitlines():
        try:
            e = json.loads(ln)
        except ValueError:
            continue
        part = e.get("part") or {}
        if part.get("type") == "step-finish":
            steps += 1
            t = part.get("tokens") or {}
            tok["input"] += t.get("input", 0)
            tok["output"] += t.get("output", 0)
            tok["reasoning"] += t.get("reasoning", 0)
            tok["cache_read"] += (t.get("cache") or {}).get("read", 0)
        if part.get("type") == "tool":
            tools += 1
    return tok, steps, tools


def run_task(task, a):
    tdir = os.path.join(B, "tasks", task)
    work = os.path.join(WORK, a.label, task)
    logp = os.path.join(B, "runs", a.label, task)
    os.makedirs(os.path.dirname(logp), exist_ok=True)
    shutil.rmtree(work, ignore_errors=True)
    pristine = B
    shutil.copytree(os.path.join(pristine, "tasks", task, "repo"), work)
    sh("git init -q && git add -A && git -c user.email=b@b -c user.name=b commit -qm init", work)
    env = dict(os.environ, PWD=work, XDG_CONFIG_HOME=os.path.join(B, "xdg", a.cfg), XDG_DATA_HOME=os.path.join(B, "xdg", "data"),
               XDG_STATE_HOME=os.path.join(B, "xdg", "state"), XDG_CACHE_HOME=os.path.join(B, "xdg", "cache"))
    if a.realdata:
        env.pop("XDG_DATA_HOME")
    prompt = a.prefix + open(os.path.join(tdir, "prompt.md"), encoding="utf-8").read().strip()
    cmd = ["opencode", "run", "--standalone", "--auto", "--archived", "--format", "json", "-m", a.model]
    if a.agent:
        cmd += ["--agent", a.agent]
    cmd.append(prompt)
    t0 = time.time()
    try:
        r = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=a.timeout, env=env)
        out, err, status = r.stdout, r.stderr, f"rc{r.returncode}"
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        err, status = "", "timeout"
    wall = round(time.time() - t0, 1)
    open(logp + ".events.jsonl", "w").write(out)
    open(logp + ".stderr.txt", "w").write(err[-20000:])
    sh("git add -A && git diff --cached HEAD > " + logp + ".diff", work)
    try:
        c = sh(["bash", os.path.join(tdir, "check.sh")], work, timeout=180, env=dict(os.environ, TASK=tdir, PYTHONDONTWRITEBYTECODE="1"))
        log = c.stdout + c.stderr
        rc = c.returncode
    except subprocess.TimeoutExpired:
        log = "check timeout"
        rc = 1
    open(logp + ".check.txt", "w").write(log)
    tok, steps, tools = usage(out)
    res = {"label": a.label, "task": task, "model": a.model, "agent": a.agent, "cfg": a.cfg, "pass": rc == 0,
           "status": status, "wall": wall, "steps": steps, "tools": tools, **tok, "check_tail": log.strip().splitlines()[-1:] }
    with open(os.path.join(B, "results.jsonl"), "a") as f:
        f.write(json.dumps(res, ensure_ascii=False) + "\n")
    print(json.dumps(res, ensure_ascii=False), flush=True)
    return res


def main():
    p = argparse.ArgumentParser()
    p.add_argument("label")
    p.add_argument("model")
    p.add_argument("--agent")
    p.add_argument("--cfg", default="cfg")
    p.add_argument("--timeout", type=int, default=1200)
    p.add_argument("--tasks", default=",".join(TASKS))
    p.add_argument("--prefix", default="")
    p.add_argument("--realdata", action="store_true")
    a = p.parse_args()
    rs = [run_task(t, a) for t in a.tasks.split(",")]
    print(f"{a.label}: {sum(r['pass'] for r in rs)}/{len(rs)} pass, {sum(r['wall'] for r in rs):.0f}s", file=sys.stderr)


if __name__ == "__main__":
    main()
