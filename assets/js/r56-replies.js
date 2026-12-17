/* Published vendor replies for /r56, read with the public anon key over plain HTTPS (no library).
   Returns [] when accounts are off or the request fails, so the scorecard never depends on it. */
import { SUPABASE_URL, SUPABASE_ANON_KEY } from "./config.js";

export async function publishedReplies(args) {
  if (!SUPABASE_URL || !SUPABASE_ANON_KEY) return [];
  try {
    const r = await fetch(SUPABASE_URL + "/rest/v1/rpc/r56_published_replies", {
      method: "POST",
      headers: { apikey: SUPABASE_ANON_KEY, Authorization: "Bearer " + SUPABASE_ANON_KEY, "Content-Type": "application/json" },
      body: JSON.stringify(args || {})
    });
    return r.ok ? await r.json() : [];
  } catch (e) {
    return [];
  }
}
