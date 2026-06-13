# Cutline review example

```text
app/routes.py:42: stdlib — custom query-string parser. Use urllib.parse.parse_qs.
app/cache.py:1-80: yagni — hand-rolled TTL cache with one caller. Inline @lru_cache until freshness is measured pain.
templates/home.html:18: delete — second CTA duplicates the primary path. Nothing replaces it.
static/app.js:120: native — JS date picker for one field. Use <input type="date">.
net: -96 lines possible
verdict: simplify before merge
```

Do not flag safety gates as bloat. A rollback file, ledger write, auth check, or real smoke test may be necessary even when it adds lines.
