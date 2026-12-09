# Structural contract correction — 2026-12-09

Correction only, not a new Daily, Special, cycle Audit or research batch. Baseline full-tree checker exit 1 reproduced on current main e9d0bb4053ab98dd8877deea4a35ff3f53a421af. The unchanged checker reported 12 structural errors.

## Root cause and boundary

Existing producer fields did not follow the repository machine grammar; missing routing did not erase the underlying evidence. Normalize fields and add explicit navigable references without weakening the checker, changing original record IDs/timestamps, fabricating execution or promoting CASE/NOTES. Generated prose punctuation is normalized; external raw materials and original observation blocks remain unchanged.

## Original custody and changed current surfaces

- [parallax/records/2026-12/2026-12-05.md](https://github.com/lostlight530/welcome-to-github/blob/e9d0bb4053ab98dd8877deea4a35ff3f53a421af/parallax/records/2026-12/2026-12-05.md), original blob abcca0c61d0213004cea11b0c3e932b8ebc0bb78
- [parallax/records/2026-12/2026-12-06.md](https://github.com/lostlight530/welcome-to-github/blob/e9d0bb4053ab98dd8877deea4a35ff3f53a421af/parallax/records/2026-12/2026-12-06.md), original blob 2c0ca555342cc2f8f389f53b399a6a3568f07cab
- [parallax/records/2026-12/2026-12-07.md](https://github.com/lostlight530/welcome-to-github/blob/e9d0bb4053ab98dd8877deea4a35ff3f53a421af/parallax/records/2026-12/2026-12-07.md), original blob f31b9fb9ef728b0a7f90ef30e8b9ff40a0d54452
- [parallax/audits/2026-W49.md](https://github.com/lostlight530/welcome-to-github/blob/e9d0bb4053ab98dd8877deea4a35ff3f53a421af/parallax/audits/2026-W49.md), original blob d674aaa8939c2b42131fd833dbe24672b8786def
- [parallax/audits/README.md](https://github.com/lostlight530/welcome-to-github/blob/e9d0bb4053ab98dd8877deea4a35ff3f53a421af/parallax/audits/README.md), original blob 3263724a0826452e1ff0f9124284b7ff191901a7
- [parallax/records/2026-12.md](https://github.com/lostlight530/welcome-to-github/blob/e9d0bb4053ab98dd8877deea4a35ff3f53a421af/parallax/records/2026-12.md), original blob 656a90db5e3017f3f711d19dd309d2394a6ef9bf
- [parallax/README.md](https://github.com/lostlight530/welcome-to-github/blob/e9d0bb4053ab98dd8877deea4a35ff3f53a421af/parallax/README.md), original blob db58eabf7408c90dde8dd477d144e616ed4cfa3d

## Validation and rollback

Baseline command: python -B -X utf8 parallax/tools/check.py, exit 1 before this correction. Run the same unchanged whole-tree checker after applying every final file and read actual PR checks before merge. Structural success is not external runtime truth, scientific replication or independent Human Review. Rollback is a focused revert of this correction PR; original bytes remain addressable at the pinned commit above.

