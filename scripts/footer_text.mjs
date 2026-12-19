// Renders the big italic "himel" wordmark to a PNG mask (white on black) for dithering.
const { chromium } = await import(process.env.PLAYWRIGHT || 'playwright');
import { readFileSync } from 'fs';
const [,, fontPath, out] = process.argv;
const b64 = readFileSync(fontPath).toString('base64');
const html = `<style>@font-face{font-family:IS;font-style:italic;src:url(data:font/woff2;base64,${b64}) format('woff2')}
body{margin:0;background:#000}div{width:1200px;height:330px;display:flex;align-items:center;justify-content:center;color:#fff;font:italic 400 330px/1 IS;letter-spacing:-6px}</style><div>himel</div>`;
const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1200, height: 330 } });
await p.setContent(html); await p.waitForTimeout(400); await p.screenshot({ path: out }); await br.close();
