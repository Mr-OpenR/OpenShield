# AdBlockTest results

Stillgate is checked on every release with **AdBlockTest**, a public web test that checks whether an
ad blocker, DNS filter or VPN catches ads, trackers and analytics.

**Thanks and credit:** AdBlockTest is made by **TurtleCute** ([Turtlecute33/adblocktest](https://github.com/Turtlecute33/adblocktest)),
a cleaned-up and updated fork of **d3ward's toolz**. Its host lists credit **Blokada** and the **OISD List**.
Thank you to all of them. Stillgate does not copy AdBlockTest's code: the release test visits the live page at
[adblock.turtlecute.org](https://adblock.turtlecute.org/) and saves what it shows.

## Latest release

- Screenshot without Stillgate: [AdBlockTest-without-Stillgate.png](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/AdBlockTest-without-Stillgate.png)
- Screenshot with Stillgate on: [AdBlockTest-with-Stillgate.png](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/AdBlockTest-with-Stillgate.png)
- Full text of both runs: [AdBlockTest-results.md](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/AdBlockTest-results.md)

The test runs in GitHub Actions (job "AdBlockTest") as part of every release, on Linux with headless Chromium.
Stillgate's hosts list is written to the system hosts file for the "with Stillgate" run. Results depend on the
blocklist (`lists/stillgate-hosts.txt`) and on what AdBlockTest tests. Cosmetic and script checks
need a browser extension; a hosts file alone does not pass them, so a low score there is expected.

## Limits

- This is one automated run on one system, not a guarantee for every device or app.
- YouTube video ads and in-app ads in games or social apps are not caught by DNS or hosts blocking.
- AdBlockTest's own page licence is CC BY-NC-SA 4.0. Stillgate is free and non-commercial. The
  screenshots show the test page's result, and are shared here for credit and as test evidence.

## Status

The AdBlockTest job has been added to the build but has not yet been confirmed by a green CI run from this page's build session. Its screenshots and results appear on the latest release only after that job succeeds.
