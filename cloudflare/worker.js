// Puente para la versión web (iPhone): el navegador no puede leer lasallyracing.es ni las hojas de Google
// directamente (CORS). Este Worker de Cloudflare las lee y las devuelve con permiso CORS.
// Solo acepta esas dos fuentes: no es un proxy abierto.
//   /lsr          -> ranking de La Sally Racing (caché 10 min)
//   /csv?u=<url>  -> hoja de Google (docs.google.com/spreadsheets/...) en CSV (caché 1 min)
const LSR = 'https://lasallyracing.es/eventos-lasallyracing';

export default {
  async fetch(req, env, ctx) {
    const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET' };
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors });
    const u = new URL(req.url);
    let target = null, ttl = 60;
    if (u.pathname === '/lsr') { target = LSR; ttl = 600; }
    else if (u.pathname === '/csv') {
      try {
        const x = new URL(u.searchParams.get('u') || '');
        if (x.protocol === 'https:' && x.hostname === 'docs.google.com' && x.pathname.startsWith('/spreadsheets/')) target = x.toString();
      } catch (e) { /* url no válida */ }
    }
    if (!target) return new Response('Catalunya Mini 4WD', { status: 404, headers: cors });
    const cache = caches.default, key = new Request(target);
    let r = await cache.match(key);
    if (!r) {
      const up = await fetch(target, { headers: { 'User-Agent': 'CatalunyaMini4WD-web' }, redirect: 'follow' });
      if (!up.ok) return new Response('error ' + up.status, { status: 502, headers: cors });
      r = new Response(await up.text(), { headers: { ...cors, 'Content-Type': up.headers.get('content-type') || 'text/plain; charset=utf-8', 'Cache-Control': 'public, max-age=' + ttl } });
      ctx.waitUntil(cache.put(key, r.clone()));
    }
    return r;
  }
};
