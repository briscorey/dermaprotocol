// Send every visit to the old *.pages.dev address to the real domain with a
// permanent (301) redirect, so search engines index dermaprotocol.org only.
// Preview deployments (<hash>.dermaprotocol.pages.dev) stay reachable but are
// marked noindex so they never compete with the live site.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "dermaprotocol.pages.dev") {
    url.hostname = "dermaprotocol.org";
    url.protocol = "https:";
    url.port = "";
    return Response.redirect(url.toString(), 301);
  }
  const response = await context.next();
  if (url.hostname.endsWith(".pages.dev")) {
    const r = new Response(response.body, response);
    r.headers.set("X-Robots-Tag", "noindex");
    return r;
  }
  return response;
}
