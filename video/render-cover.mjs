import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {chromium} from 'playwright';
const dir = path.dirname(fileURLToPath(import.meta.url));
const out = path.join(dir, 'out', 'transitions', '00-cover.png');
fs.mkdirSync(path.dirname(out), {recursive: true});
const browser = await chromium.launch({channel: 'chrome', headless: true});
try {
  const page = await (await browser.newContext({viewport: {width: 1600, height: 900}, deviceScaleFactor: 1})).newPage();
  await page.goto(pathToFileURL(path.join(dir, 'scenes', 'transitions', '00-cover.html')).href);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({path: out});
} finally { await browser.close(); }
console.log(out);
