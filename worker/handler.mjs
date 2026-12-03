const MODEL = '@cf/meta/llama-3.1-8b-instruct-fp8-fast';
// Only link known projects named in the answer, in order of first mention.
// URLs always come from our public catalog, never from model-generated text.
export function responseLinks(answer, projects) {
  const aliases = { 'projects/citystory/': ['CityWiki'] };
  return projects.map(project => {
    const names = [project.title, ...(aliases[project.path] || [])];
    const positions = names.map(name => {
      const escaped = name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const match = new RegExp(`(?:^|[^\\p{L}\\p{N}])(${escaped})(?=$|[^\\p{L}\\p{N}])`, 'iu').exec(answer);
      return match ? match.index : -1;
    }).filter(position => position >= 0);
    return { project, position: positions.length ? Math.min(...positions) : -1 };
  }).filter(item => item.position >= 0).sort((a, b) => a.position - b.position).slice(0, 3)
    .map(({project}) => ({label: project.title, path: project.path}));
}
export function createHandler(knowledge) {
  return { async fetch(request, env) {
    const origin = request.headers.get('Origin');
    const allowed = (env.ALLOWED_ORIGINS || '').split(',').map(value => value.trim());
    const headers = { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'Vary': 'Origin' };
    const reply = (body, status = 200) => new Response(JSON.stringify(body), { status, headers });
    if (!origin || !allowed.includes(origin)) return reply({ error: 'Origin not allowed' }, 403);
    headers['Access-Control-Allow-Origin'] = origin;
    headers['Access-Control-Allow-Methods'] = 'POST, OPTIONS';
    headers['Access-Control-Allow-Headers'] = 'Content-Type';
    if (new URL(request.url).pathname !== '/chat') return reply({ error: 'Not found' }, 404);
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers });
    if (request.method !== 'POST') return reply({ error: 'Method not allowed' }, 405);
    if (!request.headers.get('Content-Type')?.startsWith('application/json')) return reply({ error: 'JSON required' }, 415);
    // Bound the actual streamed body, not just the optional Content-Length header.
    let body;
    try {
      const reader = request.body?.getReader();
      if (!reader) return reply({ error: 'Missing body' }, 400);
      const chunks = []; let size = 0;
      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        size += value.byteLength;
        if (size > 16000) { await reader.cancel(); return reply({ error: 'Request too large' }, 413); }
        chunks.push(value);
      }
      const bytes = new Uint8Array(size); let offset = 0;
      for (const chunk of chunks) { bytes.set(chunk, offset); offset += chunk.length; }
      body = JSON.parse(new TextDecoder().decode(bytes));
    } catch { return reply({ error: 'Invalid JSON' }, 400); }
    const messages = body?.messages;
    if (!Array.isArray(messages) || !messages.length || messages.length > 9 ||
      messages.some((m, i) => !m || m.role !== (i % 2 ? 'assistant' : 'user') ||
        typeof m.content !== 'string' || !m.content.trim() || m.content.length > (m.role === 'user' ? 500 : 2500)) ||
      messages.at(-1).role !== 'user') return reply({ error: 'Invalid conversation' }, 400);
    try {
      const local = await env.CHAT_LIMIT.limit({ key: request.headers.get('CF-Connecting-IP') || 'unknown' });
      const global = await env.GLOBAL_LIMIT.limit({ key: 'chat' });
      if (!local.success || !global.success) return reply({ error: 'Please try again shortly' }, 429);
      // Small local retrieval keeps context costs low; recent questions support follow-ups.
      const terms = messages.filter(m => m.role === 'user').map(m => m.content).join(' ').toLowerCase().match(/[\p{L}\p{N}]+/gu) || [];
      const ranked = knowledge.projects.map(project => ({ project, score: terms.filter(term => term.length > 2 &&
        `${project.title} ${project.description} ${project.tags.join(' ')} ${project.body}`.toLowerCase().includes(term)).length }))
        .filter(item => item.score > 0).sort((a, b) => b.score - a.score).slice(0, 3);
      const index = knowledge.projects.map(p => `${p.title}: ${p.description}`).join('\n');
      const context = [knowledge.profile, knowledge.memories, 'Project index:\n' + index,
        ...ranked.map(({project}) => project.title + '\n' + project.body)].join('\n\n');
      const result = await env.AI.run(MODEL, { messages: [
        { role: 'system', content: knowledge.personality + '\n\nPUBLIC KNOWLEDGE:\n' + context }, ...messages
      ], max_tokens: 400, temperature: 0.65 });
      if (typeof result?.response !== 'string' || !result.response.trim()) throw new Error('Empty reply');
      const answer = result.response.slice(0, 2500);
      return reply({ answer, links: responseLinks(answer, knowledge.projects) });
    } catch { return reply({ error: 'AI temporarily unavailable' }, 503); }
  }};
}
