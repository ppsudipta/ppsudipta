# Public credential synchronization

Source: https://www.credly.com/users/ppsudipta/badges.json (unofficial public endpoint).
The daily workflow runs at 03:17 UTC (08:47 IST), and can be manually dispatched.
Only public, accepted badges belonging to this profile are included. Validated data
is stored in badges.json; the README region updates from the same data.
The portfolio imports this file at runtime, avoiding any cross-repository token
or automatic GitHub Pages redeployment. On a bad/incomplete response the
workflow fails without committing; a genuinely empty, valid feed is respected.
The initial snapshot was verified on 22 December 2026. updated_at is the date
of the latest content change, not a daily heartbeat. No secret or paid service
is required. GitHub may disable inactive public scheduled workflows after 60 days.
