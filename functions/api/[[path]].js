/* The go-between for the ESV and API.Bible. It holds the keys, so the app never sees them.
   Keys live in Cloudflare Pages > Settings > Variables and Secrets: ESV_API_KEY and BIBLE_API_KEY.
   Only the few requests the Bible makes are let through, and nothing is stored (their licences don't allow it). */
const ID = '[A-Za-z0-9-]{6,40}', CH = '[1-3]?[A-Z]{2,3}\\.\\d{1,3}';
const DOORS = [
  { at: /^esv\/passage\/(text|search)$/, key: 'ESV_API_KEY', to: p => `https://api.esv.org/v3/${p.slice(4)}/`, head: k => ({ Authorization: `Token ${k}` }),
    ask: ['q', 'page', 'page-size', 'include-verse-numbers', 'include-footnotes', 'include-headings', 'include-chapter-numbers', 'include-short-copyright', 'include-passage-references', 'indent-paragraphs', 'indent-poetry-lines'] },
  { at: new RegExp(`^bible/bibles(/${ID}/(chapters/${CH}|search))?$`), key: 'BIBLE_API_KEY', to: p => `https://rest.api.bible/v1/${p.slice(6)}`, head: k => ({ 'api-key': k }),
    ask: ['language', 'query', 'limit', 'offset', 'sort', 'content-type', 'include-notes', 'include-titles', 'include-chapter-numbers', 'include-verse-numbers', 'include-verse-spans'] },
];
const say = (status, error) => new Response(JSON.stringify({ error }), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' } });

export async function onRequest({ request, env, params }) {
  if (request.method !== 'GET') return say(405, 'Only reading is allowed');
  /* only the Bible's own pages may ask */
  const site = request.headers.get('sec-fetch-site'), from = request.headers.get('referer') || '';
  let ours = site === 'same-origin';
  if (!site) try { ours = new URL(from).hostname === 'bible.honest-resources.com'; } catch { ours = false; }
  if (!ours) return say(403, 'Not from here');
  const path = [params.path || []].flat().join('/'), door = DOORS.find(d => d.at.test(path));
  if (!door) return say(404, 'Not found');
  const key = env[door.key];
  if (!key) return say(503, 'Not set up yet');
  const to = new URL(door.to(path));
  for (const [k, v] of new URL(request.url).searchParams) if (door.ask.includes(k) && v.length <= 200) to.searchParams.set(k, v);
  try {
    const r = await fetch(to, { headers: { ...door.head(key.trim()), accept: 'application/json', referer: 'https://bible.honest-resources.com/' }, signal: AbortSignal.timeout(12000) });
    /* pass on the answer, but none of the other service's headers */
    return new Response(r.body, { status: r.status === 401 ? 502 : r.status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' } });
  } catch { return say(504, 'No answer'); }
}
