export class JobQueue {
  constructor({ concurrency = 1, retries = 0, backoffMs = 0, timeoutMs = 0 } = {}) {
    Object.assign(this, { concurrency, retries, backoffMs, timeoutMs });
    this.waiting = [];
    this.delayed = 0;
    this.running = 0;
    this.seq = 0;
    this.idle = [];
  }
  get pending() {
    return this.waiting.length + this.delayed;
  }
  add(fn, { priority = 0 } = {}) {
    return new Promise((resolve, reject) => {
      this._push({ fn, priority, seq: this.seq++, attempt: 0, resolve, reject });
    });
  }
  _push(job) {
    this.waiting.push(job);
    this.waiting.sort((a, b) => b.priority - a.priority || a.seq - b.seq);
    this._next();
  }
  _attempt(fn) {
    if (!this.timeoutMs) return fn();
    let t;
    return Promise.race([fn(), new Promise((_, rej) => { t = setTimeout(() => rej(new Error("timeout")), this.timeoutMs); })]).finally(() => clearTimeout(t));
  }
  _next() {
    while (this.running < this.concurrency && this.waiting.length) {
      const job = this.waiting.shift();
      this.running++;
      this._attempt(job.fn).then(
        (v) => { this.running--; job.resolve(v); this._next(); },
        (e) => {
          this.running--;
          if (job.attempt < this.retries) {
            job.attempt++;
            this.delayed++;
            setTimeout(() => { this.delayed--; this._push(job); }, this.backoffMs * 2 ** (job.attempt - 1));
          } else job.reject(e);
          this._next();
        },
      );
    }
    if (!this.running && !this.pending) this.idle.splice(0).forEach((r) => r());
  }
  onIdle() {
    if (!this.running && !this.pending) return Promise.resolve();
    return new Promise((r) => this.idle.push(r));
  }
}
