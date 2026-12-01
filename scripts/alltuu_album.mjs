#!/usr/bin/env node
/**
 * alltuu 相册 → 原图。
 *
 *   node scripts/alltuu_album.mjs <album-url> <out-dir>
 *
 * 原理：页面用 Chrome 打开（匿名即可），拦 /rest/v4c/fplN/ 的响应，
 * 里面每条媒体的 `ol` 字段就是原图直链，`n` 是原始文件名。
 * 原图只在落盘时下载，不经过任何第三方服务。
 *
 * 依赖：Google Chrome + Node >= 20（内置 fetch / WebSocket）。
 */
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";

const CHROME = process.env.CHROME ||
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PORT = 9400 + Math.floor(Math.random() * 400);
const url = process.argv[2];
const outDir = process.argv[3];

if (!url || !outDir) {
  console.error("usage: node scripts/alltuu_album.mjs <album-url> <out-dir>");
  process.exit(2);
}
if (!fs.existsSync(CHROME)) {
  console.error(`Chrome not found: ${CHROME}\nset CHROME=/path/to/Chrome`);
  process.exit(2);
}
fs.mkdirSync(outDir, { recursive: true });

const profile = fs.mkdtempSync(path.join(os.tmpdir(), "alltuu-"));
const chrome = spawn(CHROME, [
  "--headless=new", "--disable-gpu", "--no-first-run",
  `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`,
  "--user-agent=Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) " +
    "AppleWebKit/605.1.15 Version/17.0 Mobile/15E148 Safari/604.1",
  "about:blank",
], { stdio: "ignore" });

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function target() {
  for (let i = 0; i < 40; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
      const page = list.find((t) => t.type === "page");
      if (page) return page;
    } catch {}
    await sleep(250);
  }
  throw new Error("Chrome did not start");
}

function connect(wsUrl) {
  const ws = new WebSocket(wsUrl);
  let id = 0;
  const pending = new Map();
  const hits = [];
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    if (m.id && pending.has(m.id)) {
      const p = pending.get(m.id); pending.delete(m.id);
      m.error ? p.rej(new Error(JSON.stringify(m.error))) : p.res(m.result);
      return;
    }
    if (m.method === "Network.responseReceived") {
      const u = m.params.response.url;
      if (/\/rest\/v4c\/fplN\//.test(u)) hits.push({ reqId: m.params.requestId, url: u });
    }
  };
  const send = (method, params = {}) => new Promise((res, rej) => {
    const i = ++id; pending.set(i, { res, rej });
    ws.send(JSON.stringify({ id: i, method, params }));
  });
  return { ws, send, hits, ready: new Promise((r) => (ws.onopen = r)) };
}

try {
  const page = await target();
  const c = connect(page.webSocketDebuggerUrl);
  await c.ready;
  await c.send("Network.enable");
  await c.send("Page.enable");
  await c.send("Runtime.enable");
  await c.send("Page.navigate", { url });
  await sleep(8000);

  // 点 "All"，然后滚到底把更多分页拉出来
  await c.send("Runtime.evaluate", { expression: `(async()=>{
    const click=(t)=>{const els=[...document.querySelectorAll('div,span,button,a,li')]
      .filter(e=>e.innerText&&e.innerText.trim()===t);
      if(els.length){els[els.length-1].click();return 1}return 0};
    click('All'); await new Promise(r=>setTimeout(r,1200));
    for(let i=0;i<12;i++){window.scrollTo(0,document.body.scrollHeight);
      await new Promise(r=>setTimeout(r,400));}
    return 1;})()`, awaitPromise: true });
  await sleep(3000);

  const items = new Map();
  for (const h of c.hits) {
    try {
      const b = await c.send("Network.getResponseBody", { requestId: h.reqId });
      const d = JSON.parse(b.body);
      for (const it of d.d || []) {
        if (it.ol && it.n) items.set(it.n, it);
      }
    } catch {}
  }

  if (!items.size) {
    console.error("没拿到媒体列表：页面结构可能变了，或相册需要密码。");
    process.exit(1);
  }

  console.log(`列表 ${items.size} 项，开始下载 → ${outDir}`);
  let ok = 0, skip = 0, fail = 0;
  for (const [name, it] of items) {
    const dest = path.join(outDir, name);
    if (fs.existsSync(dest) && fs.statSync(dest).size > 1024) { skip++; continue; }
    try {
      const r = await fetch(it.ol, {
        headers: { Referer: "https://m.alltuu.com/", "User-Agent": "Mozilla/5.0" },
      });
      if (!r.ok) throw new Error(r.status);
      const buf = Buffer.from(await r.arrayBuffer());
      fs.writeFileSync(dest + ".part", buf);
      fs.renameSync(dest + ".part", dest);
      ok++;
      if (ok % 20 === 0) console.log(`  ${ok} …`);
    } catch (e) {
      fail++;
      console.error(`  失败 ${name}: ${e.message}`);
    }
  }
  console.log(`完成：新增 ${ok} / 已有 ${skip} / 失败 ${fail}`);
  c.ws.close();
} finally {
  chrome.kill();
  fs.rmSync(profile, { recursive: true, force: true });
}
