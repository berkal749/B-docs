# Why Random UUIDs Slow Down Your Database — Complete Knowledge Notes

**Source:** "Why Do Random UUIDs Slow Down Your Database?" (ByteByteGo)
**Video:** https://www.youtube.com/watch?v=Ec7pRxx-KhA
**Language:** Arabic (transcript) — notes written in English
**Topic:** Primary key choice, B-tree indexes, page splits, and insert performance

---

## 1. The real problem

A database can become slower as data grows even when queries and hardware look fine.

One common hidden cause: using a **random UUID** as the primary key/index key.

Symptoms:

- Inserts start feeling "heavy" (not broken, just slower).
- Memory usage climbs over time.
- Buying a bigger server helps temporarily, then the slowdown returns.

The key question to ask:

> **Where does each new row land?**

---

## 2. Library analogy (the core intuition)

Imagine a library where books are stored on shelves in sorted order by book number.

### Sequential numbers

Books are numbered 1, 2, 3, ...
A new book arrives as number 501.

- It goes to the end of the last shelf.
- No reshuffling.
- Fast.

### Random numbers

Each new book gets a random number.
A new book arrives as number 212, but that shelf is already full.

- You must keep books sorted.
- You pull half the books off the full shelf.
- You move them to a new shelf to make space.
- You insert the new book in the correct position.

If every new book lands in a random full shelf, this reshuffling happens again and again across the whole library.

That is what random IDs do to a database index.

---

## 3. How the database stores rows

A database table stores rows on **pages** (fixed-size blocks, e.g. 8 KB).

- A page is like a shelf.
- Rows inside/indexed pages are kept in sorted order by the indexed key.
- A page can hold only so many rows.

### Sequential ID inserts

With sequential IDs (1, 2, 3, ...):

- New rows belong at the end.
- The database fills the last page, then allocates a new last page.
- Old pages stay full and untouched.

Result: predictable, cheap inserts.

### Random UUID inserts

With random UUIDs:

- A new row's key can belong anywhere (middle of the structure).
- The target page may already be full.
- The database must make room while keeping order.

Result: random page touches, splits, and extra work.

![Sequential vs random inserts](assets/sequential-vs-random-inserts.svg)

---

## 4. The index is a B-tree

To find rows quickly, the database uses an **index** (commonly a B-tree).

A B-tree works like a sorted directory:

1. Start at the root (a broad range).
2. Follow the branch that contains the key.
3. Repeat down a few levels.
4. Reach the exact leaf page.

For a table with 100 million rows, this is typically only about **3–4 steps**.

This works efficiently because keys are **sorted**.

When inserts are sequential, the tree grows neatly at the right edge.
When inserts are random, inserts hit random leaf pages across the tree.

---

## 5. What a page split is

When a new row must go into a full page:

1. Allocate a new empty page.
2. Move about half the rows from the full page to the new page.
3. Insert the new row into the correct page.
4. Update the parent index entry so the tree knows about the new page.

This is a **page split**.

### Sequential IDs

- Insert goes to the last page.
- No split in the middle.
- One "hot" page stays in memory.

### Random UUIDs

- Insert lands in random pages.
- Splits happen in many places.
- Index becomes fragmented (pages are partially empty).
- The database must read/write more pages.

---

## 6. Why random UUIDs cost more

### 1) Bigger keys

- UUID: **16 bytes**
- Typical big integer counter: **8 bytes**

Bigger keys mean fewer entries fit per page.

### 2) Lower page fill

- Sequential inserts: pages end up close to **~100% full**.
- Random inserts: pages often end up around **~70% full** (because of splits/fragmentation).

### 3) Bigger index

Bigger entries + half-empty pages = much larger index.

Rough effect from the example:

- Sequential index: ~1 GB
- Random UUID index: ~3 GB (for the same number of rows)

### 4) More disk I/O

If the index no longer fits well in memory:

- The database keeps fetching random pages from disk.
- It evicts other pages to make room.
- Disk access is much slower than memory.

This explains the pattern:

- Buy bigger server → more index fits in memory → fast for a while.
- Data grows past memory again → random inserts/reads cause page churn → slow again.

The bigger server delayed the problem; it did not fix the cause.

---

## 7. When random UUIDs are fine

Random UUIDs are not always bad.

They are usually fine when:

- The table is small (e.g., tens of thousands of rows, index fits in memory).
- The workload is mostly reads and few writes.
- You need globally unique IDs generated without DB coordination.
- You need IDs that are hard to guess / safe to expose.

The trade-off matters most for **large, write-heavy, indexed tables**.

---

## 8. Better options

### Option A: Time-ordered UUID (e.g., UUIDv7)

Use a UUID variant that includes time/order so new values are roughly increasing.

- New rows land near the end of the index.
- You keep UUID-style uniqueness.
- You avoid most random-insert fragmentation.

Caveat: because it contains time, someone who sees the ID may infer approximate creation time. This is fine for many apps, but not all.

### Option B: Internal sequential ID + external UUID

- Use a simple sequential/bigint primary key inside the database (good for B-tree locality).
- Store a separate UUID column for public/external references.

This keeps inserts ordered internally while not exposing a guessable counter.

### Option C: Keep UUID, but accept the trade-off

If the table is small or write-light, simplicity may be worth more than perfect index locality.

---

## 9. If you already have a big random-UUID table

You usually do not need to rebuild everything immediately.

Practical approach:

1. Change how **new** IDs are generated (use sequential/time-ordered IDs for new rows).
2. New rows will append near the end, so the index stops getting worse.
3. Plan a careful migration/rebuild later if needed.

### How to check

Compare table size and index size. If the index is much larger than expected for the row count, random insertion/fragmentation may be a factor.

Check your database docs for the exact command (e.g., PostgreSQL table/index size functions, or MySQL table status).

---

## 10. Main takeaway

The ID type is not just a label. It affects **where rows land**.

- Sequential/time-ordered keys → new rows land at the end → fewer splits, better locality, smaller/hotter index.
- Random keys → new rows land everywhere → page splits, fragmentation, bigger index, more disk I/O.

Before scaling hardware, ask:

> **Where does each new row land?**
