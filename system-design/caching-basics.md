# Caching Basics — Complete Knowledge Notes

**Source:** "Caching in System Design Interviews w/ Meta Staff Engineer" (Hello Interview / Evan)
**Video:** https://www.youtube.com/watch?v=JRLVYf4x5qI *(title from attached transcript metadata; use the channel/video you provided if the ID differs)*
**Topic:** Caching fundamentals for system design

---

## 1. What is a cache?

A **cache** is a temporary storage layer that keeps recently/frequently used data closer and faster to access than the original source.

Why it helps:
- **Database (SSD/disk) access:** ~milliseconds
- **Memory (RAM) access:** ~nanoseconds (orders of magnitude faster)

At high request volume, this latency gap becomes huge. Caching trades some extra storage + complexity for speed and reduced load on downstream systems.

**Cache hit:** requested data is found in cache.
**Cache miss:** data is not in cache, so it must be fetched from the slower source.

![Caching overview](assets/caching-overview.svg)

---

## 2. Where caching can live

Caching can exist at multiple layers:

| Layer | What it caches | Typical use |
|---|---|---|
| Client/browser | Local data/assets | Faster repeat loads, offline-ish behavior |
| CDN / edge | Static/media responses near users | Images, JS/CSS, public pages, API edge caching |
| Application/in-process | In-memory objects in app | Very fast, but local to one instance |
| Distributed cache (Redis/Memcached) | Shared key-value data | Common app cache across many servers |
| Database/internal caches | Query/results/buffer pages | DB-level optimization (less app control) |

Rule of thumb: cache closer to the user for latency; cache shared data in a distributed cache for consistency across app instances.

---

## 3. Common caching architectures

### 3.1 Cache-aside (lazy loading) — default choice

**Flow (read):**
1. App checks cache.
2. Hit → return cached value.
3. Miss → read from DB.
4. Store result in cache.
5. Return to user.

**Pros:** only caches data that is actually requested; simple; works with Redis/Memcached.
**Cons:** first request (miss) is slower; cache can become stale unless invalidated/expired.

Use this as the default in most system design interviews.

### 3.2 Read-through

Like cache-aside, but the **cache** (or cache library/provider) loads from DB on miss instead of the app.

**Pros:** app code is simpler.
**Cons:** requires cache/framework support for DB loading.
**Common example:** CDN fetching from origin on miss.

### 3.3 Write-through

**Flow (write):** app writes to cache; cache writes synchronously to DB; write completes only after both succeed.

**Pros:** cache is warm for written data; reads after writes are fast.
**Cons:** higher write latency; may cache data never read; dual-write consistency/failure complexity.

### 3.4 Write-back (write-behind)

App writes to cache, cache flushes to DB asynchronously (often batched).

**Pros:** very fast writes / high write throughput.
**Cons:** risk of data loss if cache fails before flush; consistency is harder.

Use only when you can justify the risk (e.g., some analytics/metrics pipelines).

### Quick comparison

| Pattern | Read path | Write path | Best for | Main risk |
|---|---|---|---|---|
| Cache-aside | App checks cache, loads DB on miss | App writes DB (and invalidates/updates cache) | General purpose | Stale data / miss penalty |
| Read-through | Cache loads DB on miss | Varies | CDN/managed cache | Needs integration support |
| Write-through | Cache hit | Cache + DB sync | Read-after-write freshness | Slow writes, cache pollution |
| Write-back | Cache hit | Cache now, DB later | High write throughput | Data loss/inconsistency |

---

## 4. Eviction policies and TTL

Caches have limited space, so they need **eviction**.

### Common policies

- **LRU (Least Recently Used):** evict item not used for the longest time. Most common/default.
- **LFU (Least Frequently Used):** evict item used least often. Good for skewed access patterns.
- **FIFO (First In, First Out):** evict oldest inserted item. Simple, usually not ideal.
- **TTL (Time To Live):** item expires after a fixed time. Good for freshness/staleness control.

In practice, LRU + TTL is a common combination.

---

## 5. Common caching problems (interview favorites)

### 5.1 Cache inconsistency / stale data

Cache and DB can diverge.

Mitigations:
- **TTL** (eventual freshness)
- **Invalidate on write** (delete/update cache after DB write)
- **Write-through** (stronger read-after-write behavior, but more complexity)
- Accept eventual consistency when business allows it

There is no perfect answer; choose based on freshness requirements.

### 5.2 Cache stampede (thundering herd)

A popular key expires and many requests miss at once, all hitting the DB.

Example: homepage feed cached for 60s; when TTL expires, thousands of requests miss simultaneously.

Mitigations:
- **Request coalescing / singleflight:** only one request rebuilds the key; others wait or use stale value.
- **Lock/mutex per key** during rebuild.
- **Early refresh / soft TTL** (refresh before hard expiry).
- Add small TTL jitter to avoid synchronized expiry.

### 5.3 Hot keys

One key is so popular that one cache node gets overloaded.

Mitigations:
- Replicate the hot key across nodes.
- Local in-process cache in front of distributed cache.
- Split/shard key where possible (careful with correctness).
- Precompute/cache at CDN/edge for public content.

### 5.4 Cache penetration / useless misses (related)

Requests for nonexistent keys miss cache and hit DB repeatedly.

Mitigations:
- Cache negative results briefly (e.g., "not found", short TTL).
- Validate input.
- Bloom filter for existence checks (when appropriate).

---

## 6. How to talk about caching in an interview

1. **Start with the bottleneck:** "Reads are high / latency is high / DB is overloaded, so I’ll add a cache."
2. **Pick the layer:** CDN for static/public content, Redis/Memcached for shared app data.
3. **Default architecture:** cache-aside unless there’s a strong reason not to.
4. **Define key + value + TTL:** what is cached, by which key, and how long.
5. **Explain writes:** invalidate/update cache on DB writes; mention consistency trade-off.
6. **Mention eviction:** LRU/TTL is usually enough.
7. **Cover failure modes only when relevant:** stampede, hot keys, stale data.
8. **Quantify when possible:** hit rate, latency improvement, DB load reduction.

A good interview answer is practical: choose a simple caching strategy, then handle the real risks.
