# Changelog

All notable changes to this project will be documented in this file.

## [0.4.16] - 2026-12-28

### ⚙️ Miscellaneous Tasks

- Automate git-flow releases (#135)

## [0.4.15] - 2026-12-07

### 🚀 Features

- Rebrand UI and documentation from Cosmian to Eviden (#129)
- Migrate mkdocs to mdbook (#130)

### 🐛 Bug Fixes

- Docs: fix broken link to REST client implementation
- Docs: point RPM links to the rockylinux9 package directory (#133)

### ⚙️ Miscellaneous Tasks

- CI: drop the `toolchain` input removed from the reusable workflows (toolchain now read from `rust-toolchain.toml`)
- Bump Rust toolchain from 1.91.0 to 1.95.0 (required by cargo-deny and kmip-derive 5.30)
- Update h2 to 0.4.16 and ignore RUSTSEC-2026-0258 (h2 0.3 via actix-http)
- Docker: drop unused wget install that broke the image build
- Refresh Cargo.lock (security advisories); pin `kmip-derive =5.16.2` so `cargo publish` verification compiles; cargo-deny ignores for unfixable transitive advisories
- Fix clippy 1.95 lints

## [0.4.14] - 2026-02-16

### 🚀 Features

- Bump KMS CLI crate from 5.16.0 to 5.16.1

## [0.4.13] - 2026-02-15

### 🚀 Features

- Bump KMS CLI crate from 5.15.0 to 5.16.0

## [0.4.12] - 2026-01-22

### 🚀 Features

- Bump KMS CLI crate from 5.14.1 to 5.15.0

## [0.4.11] - 2026-01-21

### 🚀 Features

- Bump KMS CLI crate from 5.14.0 to 5.14.1

## [0.4.10] - 2025-12-15

### 🚀 Features

- Bump KMS CLI crate from 5.13.0 to 5.14.0

## [0.4.9] - 2025-12-08

### 🚀 Features

- Bump KMS CLI crate from 5.12.0 to 5.13.0

## [0.4.8] - 2025-11-19

### 🚀 Features

- Bump KMS CLI crate from 5.11.0 to 5.12.0

### ⚙️ Miscellaneous Tasks

- *(windows)* Fix artifacts path
- *(windows)* Fix path cosmian_findex_server in dumpbin command

## [0.4.7] - 2025-10-28

### 🚀 Features

- Bump KMS CLI crate from 5.10.0 to 5.11.0

### ⚙️ Miscellaneous Tasks

- Discard semver check du to ml-kem incompatibility

## [0.4.6] - 2025-10-22

### 🐛 Bug Fixes

- Use stable toolchain (#122)
- *(client)* Make 127.0.0.1 default server URL (#123)

### ⚙️ Miscellaneous Tasks

- Split cargo cargo_build.sh into multiple files (#121)

## [0.4.5] - 2025-09-15

### ⚙️ Miscellaneous Tasks

- Merge tag '0.4.4' into develop

## [0.4.4] - 2025-09-15

### 🚀 Features

- Bump KMS CLI crate from 5.8.1 to 5.9.0

## [0.4.3] - 2025-09-05

### 🐛 Bug Fixes

- Update http client and kms cli (#119)

### ⚙️ Miscellaneous Tasks

- Merge branch 'release/0.4.2' into develop

## [0.4.2] - 2025-08-22

### 🚀 Features

- Add support of HTTP forward proxy (#117)

## [0.4.1] - 2025-08-07

### 🚀 Features

- Update findex to 8.0 (#100)

### 🐛 Bug Fixes

- Test_findex_server must remain dev-dependency (#99)
- Set crates version independently of workspace version (#104)

### ⚙️ Miscellaneous Tasks

- Update version of GH action cargo-deny (#101)
- Add publish crates GH action
- Split workflow nursery into several

## [0.4.0] - 2025-07-23

### 🚀 Features

- SQLITE DB (#76)
- Use Findex 7.1 and add SqliteMemory with MemoryADT impl (#91)

### 🐛 Bug Fixes

- Concurrency bug (#72)
- Guarded write concurrent test (#88)
- Invert fips feature (#89)

### 🚜 Refactor

- Move clap actions from client repo (#83)
- Remove packaging of cli

### 🧪 Testing

- Add helper for RestClient instantiation

## [0.3.0] - 2025-04-11

### 🚀 Features

- [**breaking**] Update permission management flow, no more mutex ([#45](https://github.com/Cosmian/findex-server/pull/45))
- Semaphore for CLI parallelism ([#46](https://github.com/Cosmian/findex-server/pull/46))
- Parallelism for write only ([#50](https://github.com/Cosmian/findex-server/pull/50))
- Delegate encryption to KMS writing a custom encryption layer ([#47](https://github.com/Cosmian/findex-server/pull/47))
- Move all CLI relative crates on <https://github.com/Cosmian/cli> ([#59](https://github.com/Cosmian/findex-server/pull/59))

### 🐛 Bug Fixes

- Reduce cloning ([#54](https://github.com/Cosmian/findex-server/pull/54))
- Limit number of concurrent network calls ([#58](https://github.com/Cosmian/findex-server/pull/58))
- Reuse CLI ([#64](https://github.com/Cosmian/findex-server/pull/64))
- RUSTSEC-2025-0022: `openssl`: Use-After-Free in Md::fetch and Cipher::fetch

### 📚 Documentation

- Review menu and rename Findex server

### ⚙️ Miscellaneous Tasks

- Add ubuntu 20.04 and 22.04 to releases
- Remove Ubuntu 20.04 support according to Github ([#56](https://github.com/Cosmian/findex-server/pull/56))
- Move test_findex_server and cosmian_findex_client ([#61](https://github.com/Cosmian/findex-server/pull/61))
- Fix cli tests ([#66](https://github.com/Cosmian/findex-server/pull/66))
- Add reusable workflows ([#69](https://github.com/Cosmian/findex-server/pull/69))

## [0.2.0] - 2025-02-03

### 🚀 Features

- Support findex v7 ([#37](https://github.com/Cosmian/findex-server/pull/37))

### ⚙️ Miscellaneous Tasks

- Remove concurrency GH blocker
- Add Linux packages for Debian and RHEL

## [0.1.1] - 2025-01-09

### 🚀 Features

- Server returns index_id in json response ([#26](https://github.com/Cosmian/findex-server/pull/26))

### 🐛 Bug Fixes

- Save configuration file outside of clap actions ([#25](https://github.com/Cosmian/findex-server/pull/25))

### ⚙️ Miscellaneous Tasks

- Add concurrency blocking instruction

## [0.1.0] - 2024-12-09

### 🚀 Features

- Add server side logic for:
  - Add OpenID Connect authentication and PKCS12 authentication
  - Add permission mechanism for multi-clients purposes
  - Create encrypted indexes with Findex v6
  - Create routes for datasets encryption
- Add Command Line Interface to operate indexes creation and keywords queries

<!-- generated by git-cliff -->
