# Rate Limiting Algorithms — Complete Knowledge Notes

**Source:** "Five Rate Limiting Algorithms ~ Key Concepts in System Design" (ByteByteGo, YouTube)
**Video:** https://www.youtube.com/watch?v=mQCJJqUfn9Y
**Topic:** Rate limiting for system stability and traffic control

---

## 1. What is rate limiting?

**Rate limiting** is a technique that controls how many requests a client/system can make in a given period of time.

Its purpose is to prevent overload and keep services stable, especially under high traffic.

### Why it matters

- **Protects system stability:** prevents too many requests from crashing a service.
- **Fair usage:** stops one user/client from consuming all resources.
- **Traffic shaping:** smooths bursts so downstream services can keep up.
- **Common interview topic:** tests understanding of traffic management and performance trade-offs.

### Example

During a flash sale on an e-commerce site, rate limiting can prevent too many users from hitting the system at once and causing a crash. In API services, it prevents one abusive client from disrupting access for others.

---

## 2. The five algorithms

1. **Leaky Bucket**
2. **Token Bucket**
3. **Fixed Window Counter**
4. **Sliding Window Log**
5. **Sliding Window Counter**

---

## 3. Leaky Bucket

![Leaky bucket diagram](assets/leaky-bucket.svg)

### Idea

Imagine a bucket with a small hole at the bottom. Water (requests) can be poured in at any rate, but it leaks out at a **constant** rate. If the bucket is full, extra water overflows and is discarded.

In computer systems, the leaky bucket is usually implemented as a **FIFO queue**:

- Incoming requests enter the queue.
- The system processes requests from the queue at a fixed rate.
- If the queue is full, new requests are **rejected/dropped**.

### Example (from the video)

- Queue capacity = 5
- Processing rate = 2 requests/second

1. At second 1, 4 requests arrive → all 4 are queued.
2. System processes 2 requests/sec → 2 processed, 2 remain.
3. At second 2, 3 more requests arrive → 2 fit (queue reaches capacity 5), 1 is rejected.
4. System keeps processing 2/sec until the queue drains.

### Pros

- **Smooth, stable output rate** (prevents sudden bursts from hitting downstream services).
- **Simple and easy to implement**.
- **Memory efficient** (fixed queue size).

### Cons

- **Bursts are not handled well**: even short bursts can fill the queue and cause drops.
- **Less flexible** for workloads that legitimately spike.

### Good for

- Traffic shaping / enforcing a steady processing rate.
- Network traffic management, message queues, background job processing.

---

## 4. Token Bucket

![Token bucket diagram](assets/token-bucket.svg)

### Idea

A bucket holds **tokens**.

- Tokens are added at a fixed rate (refill rate).
- The bucket has a maximum capacity (extra tokens are discarded / not stored beyond max).
- Each incoming request must consume a token to be processed.
- If no token is available, the request is rejected (or delayed, depending on implementation).

### Example (from the video)

- Bucket capacity = 5 tokens
- Refill rate = 2 tokens/second
- Bucket starts full (5 tokens)

1. 4 requests arrive immediately → 4 tokens consumed, 4 requests allowed, 1 token left.
2. Over the next second, 2 tokens are added → bucket would be 3, but capacity logic in the video leaves it ready for the next burst (max 5).
3. If 5 requests arrive at once and 5 tokens are available → all pass. If tokens are empty, requests are rejected until refill.

### Pros

- **Allows controlled bursts** (as long as tokens are available).
- **Flexible** compared to leaky bucket.
- **Simple and common** in practice.

### Cons

- Needs careful tuning of **bucket size** and **refill rate**.
- If poorly configured, it can still allow overload or reject too much traffic.

### Good for

- APIs that need a steady average rate but should tolerate short bursts.
- User-facing systems where occasional spikes are normal.

---

## 5. Fixed Window Counter

![Fixed window counter diagram](assets/fixed-window.svg)

### Idea

Time is divided into fixed windows (e.g., 1 minute). Each window has a counter.

- For each request, increment the counter for the current window.
- If counter ≤ limit → allow.
- If counter > limit → reject until the next window.
- Counter resets at the window boundary.

### Example (from the video)

- Window = 1 minute
- Limit = 5 requests/minute

Window 1 (00:00–01:00): 3 requests arrive → all allowed (count = 3).
Window 2 (01:00–02:00): 5 requests arrive quickly → allowed; a 6th arrives at 01:30 → rejected. Counter resets at 02:00.
Window 3 (02:00–03:00): 2 requests → allowed.

### Pros

- **Very simple** to understand and implement.
- **Memory efficient** (just a counter per window/key).
- Easy to reason about for basic quotas.

### Cons

- **Boundary burst problem:** a client can send max requests at the end of one window and max again at the start of the next window, effectively getting ~2× the limit in a short time span.

### Good for

- Simple rate-limiting needs with steady traffic.
- Coarse quotas where boundary bursts are acceptable.

---

## 6. Sliding Window Log

![Sliding window log diagram](assets/sliding-window-log.svg)

### Idea

Keep a **log of timestamps** for each request.

For every new request:
1. Remove timestamps older than the current window (they are expired).
2. Count remaining timestamps in the log.
3. If count < limit → allow and add current timestamp.
4. If count ≥ limit → reject.

The window "slides" with time, so it is not tied to fixed boundaries.

### Example (from the video)

- Limit = 3 requests per 10 seconds

- t=1s: request arrives → log empty → allow, log = [1]
- t=3s: allow, log = [1, 3]
- t=8s: allow, log = [1, 3, 8]
- t=9s: 3 requests already in last 10 seconds → reject
- t=12s: remove expired entry (1s is older than 12−10=2s) → log becomes [3, 8], allow, log = [3, 8, 12]

### Pros

- **Accurate** rate limiting (no fixed-window boundary burst).
- Smooth enforcement over a true rolling window.

### Cons

- **Higher memory usage**: stores a timestamp per request.
- **More computation**: must clean up expired timestamps.
- Can be expensive at very high request volumes.

### Good for

- Cases where accuracy matters and request volume per key is manageable.
- Systems that can afford memory/cleanup cost (often backed by Redis sorted sets).

---

## 7. Sliding Window Counter

![Sliding window counter diagram](assets/sliding-window-counter.svg)

### Idea

A hybrid of **fixed window counter** and **sliding window log**.

It keeps counters for the current and previous fixed windows, then estimates the request count in the sliding window using a weighted formula:

> estimated_count = (previous_window_count × overlap_percentage_of_previous_window) + (current_window_count)

This avoids storing every timestamp while reducing the boundary problem.

### Example (from the video)

- Limit = 10 requests/minute
- Previous window count = 8
- Current window count = 4
- Current window is 45 seconds into the minute → 75% elapsed, so previous window overlaps by 25%

Calculation:

> estimated = 8 × 25% + 4 × 100% = 2 + 4 = 6

Since 6 ≤ 10, the request is **allowed**.

### Pros

- **More accurate than fixed window** (smooths boundary effect).
- **More memory efficient than sliding window log** (only counters, not per-request timestamps).
- Good practical trade-off.

### Cons

- **Approximation**, not perfectly exact (assumes requests are evenly distributed in the previous window).
- Slightly more complex than fixed window.

### Good for

- High-traffic systems needing a good balance of accuracy and efficiency.
- Real-world API gateways / distributed rate limiting.

---

## 8. Quick comparison

| Algorithm | Burst handling | Accuracy | Memory | Main downside |
|---|---|---|---|---|
| Leaky Bucket | Poor (smooths/queues) | Good for steady output | Low | Drops bursts; not flexible |
| Token Bucket | Good (controlled bursts) | Good | Low | Needs tuning (size/refill) |
| Fixed Window Counter | Poor at boundaries | Low near boundaries | Very low | Boundary allows ~2× burst |
| Sliding Window Log | Good | High (exact rolling window) | High | Stores timestamps per request |
| Sliding Window Counter | Good | Medium-high (estimate) | Low | Approximate (assumes even spread) |

---

## 9. How to choose

- Need a **steady processing rate** / traffic shaping → **Leaky Bucket**.
- Need to allow **short bursts** but keep an average rate → **Token Bucket**.
- Need the **simplest** quota mechanism → **Fixed Window Counter**.
- Need **high accuracy** and can afford memory → **Sliding Window Log**.
- Need a **practical balance** of accuracy and efficiency → **Sliding Window Counter**.

The right choice depends on traffic pattern, accuracy requirements, memory budget, and how strict the limit must be.
