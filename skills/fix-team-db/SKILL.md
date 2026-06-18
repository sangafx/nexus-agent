---
name: fix-team-db
description: Fix the missing lockRetry module in team-db CLI tool that causes "Cannot find module './lockRetry'" error.
---

# Fix team-db LockRetry Module

The `team-db` CLI tool fails with `Cannot find module './lockRetry'` because the `lockRetry.ts` file is missing from `/opt/team-skills/team-db/`.

## Steps

1. Create the missing file:

```bash
sudo bash -c 'cat > /opt/team-skills/team-db/lockRetry.ts << "EOF"
import { sleep } from "bun";

const MAX_RETRIES = 5;
const BASE_DELAY_MS = 200;
const MAX_DELAY_MS = 3000;

export async function withLockRetry<T>(fn: () => Promise<T>): Promise<T> {
  let lastError: unknown;

  for (let attempt = 0; attempt <= MAX_RETRIES; attempt++) {
    if (attempt > 0) {
      const delay = Math.min(BASE_DELAY_MS * 2 ** (attempt - 1), MAX_DELAY_MS);
      console.warn(
        `team-db: lock contention (attempt ${attempt}/${MAX_RETRIES}), retrying in ${delay}ms...`
      );
      await sleep(delay);
    }

    try {
      return await fn();
    } catch (err: unknown) {
      const msg = (err as Error)?.message ?? "";
      if (
        msg.includes("locked") ||
        msg.includes("LOCK") ||
        msg.includes("database is locked") ||
        msg.includes("SQLITE_BUSY") ||
        msg.includes("SQLITE_LOCKED")
      ) {
        lastError = err;
        continue;
      }
      throw err;
    }
  }

  throw lastError ?? new Error("max retries exceeded");
}
EOF'
```

2. Verify it works:
```bash
team-db "SELECT 1 AS test"
```
