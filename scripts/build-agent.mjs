import { readFile, readdir, mkdir, writeFile } from 'node:fs/promises';
import { parse } from 'yaml';
const read = path => readFile(new URL('../' + path, import.meta.url), 'utf8');
const clean = text => text.replace(/<!--[\s\S]*?-->/g, '').trim();
const personality = clean(await read('agent/personality.md'));
const profile = clean(await read('agent/about-jb.md'));
const memories = clean(await read('agent/memories.md'));
const projects = [];
for (const file of (await readdir(new URL('../src/content/projects/', import.meta.url))).sort()) {
  if (!file.endsWith('.md')) continue;
  const match = (await read('src/content/projects/' + file)).match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$/);
  if (!match) throw new Error('Invalid project frontmatter: ' + file);
  const data = parse(match[1]);
  if (data.published === false) continue;
  projects.push({ title: data.title, description: data.description, tags: data.tags,
    path: 'projects/' + file.slice(0, -3) + '/', body: clean(match[2]) });
}
await mkdir(new URL('../worker/generated/', import.meta.url), { recursive: true });
await writeFile(new URL('../worker/generated/knowledge.json', import.meta.url), JSON.stringify({ personality, profile, memories, projects }, null, 2));
console.log(`Prepared agent knowledge from ${projects.length} published projects.`);
