# Research routes — what works, what is walled

Loaded during Phase 1 and Phase 2. The point of this file is that rediscovering a wall is the
most expensive thing an agent does, and it has been paid for several times already.

## Phase 1 — our own record, in this order

| Route | Call | Notes |
|---|---|---|
| Vault + old knowledge | `mcp__plugin_qmd_qmd__query` then `get` | One index over the vault, `~/snlk`, the old iCloud vault and two backups. Always send a `lex` AND a `vec` sub-query, always set `intent`. Never browse folders. |
| Session memory | `mcp__plugin_claude-mem_mcp-search__search` | Three steps: `search` for an index, `timeline` around the hits, `get_observations` on the ids you pick. Not one call. |
| Transcripts | `mcp__ccd_session_mgmt__search_session_transcripts` | Finds things the memory layer never summarised. |
| Filesystem | `grep -ril <subject> ~/senlik ~/snlk` | Excludes aside, this is the backstop when the index is stale. |
| Client folder | `ls ~/senlik/vault/business/clients/` | **Numbered** (`0015-acme-insurance`). A folder with the bare name may be an empty decoy created by an earlier session. Check both and say which one is live. |
| Standing directives | `vault/business/findings.md` | Capped at 30 rows. Read all of it, it is short. |
| Incident memory | `grep -ril <subject> vault/business/learnings/` | Also grep for the ROUTE you are about to use, not only the subject. |

Stop Phase 1 when two independent internal sources agree, or when you have exhausted the list.

## Phase 2 — the live state

Scraping is `scrapling`, always. Never WebFetch, never curl, never firecrawl as a first choice.

```
1. scrapling extract get URL out.md --ai-targeted
2. scrapling extract fetch URL out.md --ai-targeted        (needs JS)
3. scrapling extract stealthy-fetch URL out.md --solve-cloudflare   (blocked)
```

Preflight once, before any fan-out, or rung 2 and 3 silently write nothing:

```bash
~/.local/share/uv/tools/scrapling/bin/playwright install chromium
ls ~/Library/Caches/ms-playwright/ | grep -q chromium_headless_shell || \
  ~/.local/share/uv/tools/scrapling/bin/patchright install chromium
```

### Checks that belong in every funnel research pass

- **Tracking.** `extract fetch <url> x.html --network-idle`, then grep `fbq(`,
  `facebook.com/tr`, `connect.facebook.net`, `gtag(`, `googletagmanager`. Rung 1 raw HTML misses
  anything injected by GTM or JS: 6 of 16 sites gave a false "no pixel" that way. **Never claim
  "no pixel" from rung 1.** No pixel means no attribution, which makes every paid node on the
  canvas a prerequisite problem rather than a channel.
- **Dead conversion surfaces.** grep the rendered HTML for `tel:`, `mailto:`, `#`, and for
  template placeholders: `123-4567`, `example.com`, `yourname`, `lorem`, the site builder's own demo address. A
  placeholder phone number on a live site is the cheapest fix on any board and the one that
  keeps not getting done. It belongs on the canvas as a red dead-end.
- **Booking and forms.** Find where each form actually posts. A form with no destination is a
  GATED node, not a LIVE one.
- **Reviews and local presence.** Maps pack position decides whether organic is a real top-of-
  funnel source or a line on a diagram.

### Known walls, do not rediscover

- `x.com` and `yelp.com` are walled at every scrapling rung. For X use `~/snlk/_tools/twx`
  (`twx status` first; exit 2 means no account in the pool, report X as could-not-fetch).
- Instagram profile pages yield nothing usable even at rung 2. Cite secondary sources.
- Reddit: rung 2 only. Rung 1 returns 200 with no comment thread. Confirm a real thread by
  grepping for `u/<name>` plus relative timestamps, never by byte count.
- Google Shopping SERP is walled for scrapling and Playwright on this IP. The desktop app's
  built-in browser loads it.
- Regulated-licence lookups (NAIC SBS and most state DOI portals) need terms acceptance and
  are not scrapeable. An advertised service area is NOT a licence list. Draw a gate.

### The status distinction that matters

**"Could not fetch" and "found nothing" are different findings.** Collapsing them turns a tool
failure into an accusation about the business. When a whole batch of checks fails at once,
suspect the tool before you suspect the subject.
