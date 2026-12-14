# Third-party notices

Stillgate is released under the MIT License (see `LICENSE`). This file lists everything
Stillgate uses from other people and the license each one carries.

## Blocklist (`lists/stillgate-hosts.txt`)

The blocklist is compiled only from sources released under the **MIT License**. Each source
is listed with its project page; the license is the one stated on that project's page and
in its `LICENSE` file.

| Source | What we took | License |
|---|---|---|
| Steven Black hosts, ad-hoc list (`data/StevenBlack/hosts`) | ad and tracker domains | MIT |
| FadeMind hosts.extras, `add.Spam` / `add.Risk` / `UncheckyAds` | spam, risk and ad domains | MIT |
| Mitchell Krog, Badd Boyz Hosts | ad and malware domains | MIT |
| hostsVN | ad and tracker domains | MIT |

Domain names themselves are facts, but we still only copy from sources whose license allows
redistribution. The merged file keeps the source list in its header.

**Deliberately not included:** the full Steven Black "unified" hosts file. It also contains
the MVPS hosts list (CC BY-NC-SA 4.0, which forbids commercial use and requires share-alike),
the AdAway list (CC BY 3.0), KADhosts (CC BY-SA 4.0), someonewhocares.org ("non-commercial
with attribution") and yoyo.org (no license). Those terms do not fit an MIT project.

The built-in list (`android/app/src/main/assets/blocklist_builtin.txt`) was written for this
project from publicly known advertising and tracking domain names.

## Desktop program (Windows, macOS, Linux)

| Component | Used for | License |
|---|---|---|
| Python 3.12 (embeddable package, python.org) | runs the desktop program on Windows | Python Software Foundation License |
| pywebview | the app window | BSD-3-Clause |
| pythonnet, clr_loader, cffi, pycparser | Windows window engine | MIT / BSD (see each project) |
| bottle, proxy_tools, typing_extensions | pywebview support | MIT / PSF (see each project) |
| certifi | trusted certificates for downloads | MPL-2.0 |
| PyInstaller | builds the macOS and Linux programs | GPL-2.0 with the bootloader exception |
| Inno Setup | builds the Windows installer | free to use and distribute installers |

The Windows installer contains the official, unmodified `python.exe` and `pythonw.exe`,
which are digitally signed by the Python Software Foundation.

## Android app

The Android app uses only the Android framework (Apache-2.0 for the Android Open Source
Project, used under its terms). The Gradle wrapper (`android/gradlew`,
`android/gradle/wrapper/`) is Apache-2.0.

## Images and fonts

- The Stillgate logo and TV banner were drawn for this project. The banner text is set in
  DejaVu Sans, which is free to embed in images.

## Services

- **AdGuard DNS** is used by the iPhone, iPad and Mac profile (`apple/`). AdGuard DNS is a
  free public service run by AdGuard Software Ltd. Its public DNS use is covered by AdGuard's
  own terms. Stillgate is **not affiliated with, endorsed by, or sponsored by AdGuard**.

## Names and trademarks

Product and company names mentioned in the guides (Windows, macOS, Android, Chrome, Edge,
Firefox, Spotify and others) are used only to describe where the program works. They belong
to their owners.
