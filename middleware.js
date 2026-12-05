// Password gate for the whole site (HTTP Basic Auth).
// The password lives in the Vercel environment variable SITE_PASSWORD.
// Any user name is accepted; only the password is checked.
// Without SITE_PASSWORD the site stays closed.

export const config = { matcher: '/:path*' };

const realm = 'Swiss Re case study';

function ask() {
  return new Response('Password required.', {
    status: 401,
    headers: { 'WWW-Authenticate': `Basic realm="${realm}", charset="UTF-8"`, 'Cache-Control': 'no-store' },
  });
}

function same(a, b) {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

export default function middleware(request) {
  const password = process.env.SITE_PASSWORD;
  if (!password) return new Response('This page is not open yet.', { status: 503, headers: { 'Cache-Control': 'no-store' } });

  const header = request.headers.get('authorization') || '';
  if (!header.startsWith('Basic ')) return ask();
  let decoded = '';
  try { decoded = new TextDecoder().decode(Uint8Array.from(atob(header.slice(6)), c => c.charCodeAt(0))); } catch { return ask(); }
  const given = decoded.slice(decoded.indexOf(':') + 1);
  if (!same(given, password)) return ask();
  // let the request through to the static files
  return new Response(null, { headers: { 'x-middleware-next': '1' } });
}
