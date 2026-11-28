# ARM Linux availability

Checked on 2026-11-28 for Typeless 2.5.0 and the ARM support request concerning [Omarchy package PR #1294](https://github.com/omacom/omarchy-pkgs/pull/1294).

The vendor's [Linux update feed](https://typeless-static.com/desktop-release/latest-linux.yml) identifies version 2.5.0, released on 2026-11-20. It lists only `Typeless-2.5.0-x64.deb` and `Typeless-2.5.0-x64.rpm`, with checksums. Neither the [official download page](https://www.typeless.com/downloads) nor the [Linux release notes](https://www.typeless.com/help/release-notes/linux) identifies an ARM Linux package. The download page was also checked with a Linux aarch64 browser user agent.

To check whether an ARM artifact exists outside the main Linux feed, HTTP HEAD requests to the same official release host produced these results.

| Object under `https://typeless-static.com/desktop-release/` | HTTP status |
| --- | --- |
| `latest-linux.yml` | 200 |
| `Typeless-2.5.0-x64.deb` | 200 |
| `latest-linux-arm64.yml` | 404 |
| `latest-linux-aarch64.yml` | 404 |
| `Typeless-2.5.0-arm64.deb` | 404 |
| `Typeless-2.5.0-arm64.rpm` | 404 |
| `Typeless-2.5.0-aarch64.deb` | 404 |
| `Typeless-2.5.0-aarch64.rpm` | 404 |

These checks establish that the published Linux feed and the tested ARM artifact names do not provide an ARM build. They cannot rule out a private beta or an undisclosed distribution channel.

The [AUR typeless-bin recipe](https://aur.archlinux.org/cgit/aur.git/plain/PKGBUILD?h=typeless-bin) for 2.5.0-1 also declares `arch=('x86_64')`, downloads the official x64 Debian package and uses the vendor's `build/linux/x64` input helper directory.

The compatibility package remains x86_64 pending a native ARM Linux vendor build. Its C++ components are built from source, but the vendor application and native input helper are required to validate the integration. The exact runtime fingerprints and x64 helper path used by the tests are architecture-specific. An ARM package build alone cannot establish dictation or desktop compatibility.

When an official ARM Linux artifact becomes available, qualify the actual architecture-specific artifact using [the release procedure](releasing.md) and [QA checklist](qa.md). Verify its architecture and checksum, qualify the bundle/native helper and update the package architecture support after the native desktop tests pass on aarch64. Record the ARM results separately from the x86_64 results.
