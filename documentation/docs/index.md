<!-- markdownlint-disable MD033 -->
<!-- markdownlint-disable-next-line MD041 -->
<div class="ev-hero">
<p class="ev-eyebrow">Data protection · Encrypted search</p>

# Findex Server

<p class="ev-lead">Findex Server indexes and searches encrypted data on a server you do not trust: keywords, queries and results stay encrypted end to end.</p>
<p class="ev-cta"><a class="ev-btn" href="https://eviden.com/sites/default/files/2026-10/Eviden-Data-Protection-Findex_EN.pdf">Download factsheet</a><a class="ev-btn" href="https://eviden.com/en/contact/experts">Speak with an expert</a><a class="ev-btn ev-btn--ghost" href="quick_start.html">Get started</a></p>
</div>

<p class="ev-eyebrow">Overview</p>

## Search encrypted data without exposing sensitive information

Findex enables fast and efficient queries on encrypted datasets, allowing organizations to preserve data confidentiality while maintaining search capabilities and operational efficiency.

<ul class="ev-check"><li><strong>Secure exact search</strong>: Enables you to find precise matches in encrypted databases (e.g. search for confidential encrypted names or identifiers).</li><li><strong>Search by prefix or suffix</strong>: Offers partial queries, such as "begins with" or "ends with" (e.g. "Mar*" for all items beginning with "Mar").</li><li><strong>Massive, high-performance indexing</strong>: Designed to index high volumes of data (such as bank transactions or RGPD data), Cosmian findex remains ultra-performant, with latency of just 8 microseconds for searches and 12 microseconds for inserts.</li></ul>

Findex Server is a high-performance, open-source server application written in Rust that implements the Findex protocol and offers a REST API to store encrypted indexes and perform search queries on them. Findex Server mainly is an authentication layer and therefore all data-critical manipulations are performed by a database.

<div class="ev-anim" data-product="findex" data-video-base="videos/"></div>

<p class="ev-eyebrow">Key features</p>

## What sets Findex Server apart

<div class="ev-features">
<div class="ev-feature"><span class="ev-icon" data-icon="search"></span><h3>Secure exact search</h3><p>Find precise matches in encrypted databases, for example confidential encrypted names or identifiers.</p><ul class="ev-check"><li>The client encrypts the keyword before the query leaves it</li><li>The server searches the encrypted indexes and returns encrypted results</li><li>Partial queries: "begins with" or "ends with"</li></ul></div>
<div class="ev-feature"><span class="ev-icon" data-icon="cpu"></span><h3>High-performance indexing</h3><p>Designed to index high volumes of data, such as bank transactions or GDPR data.</p><ul class="ev-check"><li>8 µs per search, 12 µs per insert, per the factsheet</li><li>Concurrent and database-independent protocol</li></ul></div>
<div class="ev-feature"><span class="ev-icon" data-icon="users"></span><h3>Access control per Index ID</h3><p>An Index ID partitions the indexed data: its encrypted indexes and the encrypted data that has been indexed.</p><ul class="ev-check"><li>The user who creates an Index ID becomes its <code>admin</code></li><li>The admin gives other users the <code>reader</code>, <code>writer</code> or <code>admin</code> role</li><li>Every server endpoint checks the user's role first</li></ul></div>
<div class="ev-feature"><span class="ev-icon" data-icon="id"></span><h3>Authentication</h3><p>The server authenticates every user before checking permissions.</p><ul class="ev-check"><li><a href="authentication.html">OpenID Connect with JWT access tokens</a></li><li>PKCS12 certificates with mutual authentication (client ↔ server)</li></ul></div>
</div>

<p class="ev-eyebrow">Benefits</p>

## Keep data encrypted while you search it

<div class="ev-benefits">
<div class="ev-benefit"><span class="ev-letter" aria-hidden="true">S</span><h3>Search without exposing data</h3><p>The server is considered honest-but-curious: it follows the protocol but tries to learn as much as possible from the data it processes.</p><ul class="ev-check"><li>The server does not know how the indexes or the datasets they contain are encrypted</li><li>It only runs search queries on the encrypted indexes and returns the results to the client</li><li>No useful information about the plaintext data is leaked, and the minimum of information during search queries</li></ul></div>
<div class="ev-benefit"><span class="ev-letter" aria-hidden="true">K</span><h3>Keep the keys</h3><p>All encryption and decryption operations are performed on the client side.</p><ul class="ev-check"><li>The server only ever sees encrypted data</li><li>Users retain full control over their encryption keys</li><li>Encrypted data stolen from the server is useless without the keys</li></ul></div>
<div class="ev-benefit"><span class="ev-letter" aria-hidden="true">H</span><h3>High volumes</h3><p>Designed to index high volumes of data, such as bank transactions or GDPR data.</p><ul class="ev-check"><li>Latency of 8 µs for searches and 12 µs for inserts, per the factsheet</li><li>Large database indexes can be outsourced securely without compromising usability</li></ul></div>
</div>

<p class="ev-eyebrow">Why Eviden</p>

## Why choose Findex Server

<div class="ev-why">
<div><h3>Open source, written in Rust</h3><p>Findex Server is a high-performance, open-source server application written in Rust.</p><ul class="ev-check"><li>Source code on <a href="https://github.com/Cosmian/findex-server">GitHub</a></li><li>The Findex protocol is published in the <a href="https://eprint.iacr.org/2024/1541">IACR ePrint archive</a></li></ul></div>
<div><h3>Works with Eviden KMS for keys</h3><p>The <a href="../key_management_system/kms_clients/index.html">Eviden CLI</a> drives both the KMS and Findex Server.</p><ul class="ev-check"><li>The key encryption key and the seed key are created in the KMS</li><li>The data encryption keys are wrapped by the KMS (RFC 5649)</li></ul></div>
<div><h3>Redis backend</h3><p>Findex Server relies on Redis for data persistence instead of an ad-hoc storage engine.</p><ul class="ev-check"><li>For now, only Redis database is supported</li><li>The server stores indexes and datasets as opaque key-value entries</li></ul></div>
</div>

<p class="ev-eyebrow">FAQ</p>

## Frequently asked questions

<div class="ev-faq">
<details><summary><span class="ev-faq__n">01</span><span>What is Findex?</span></summary><div class="ev-faq__a"><p>Findex is a cryptographic protocol designed to make search queries on an untrusted cloud server securely. It is concurrent and database-independent, allowing large database indexes to be outsourced securely without compromising usability. Findex Server implements it behind a REST API.</p></div></details>
<details><summary><span class="ev-faq__n">02</span><span>What does the server learn?</span></summary><div class="ev-faq__a"><p>The server is assumed honest-but-curious: it follows the protocol but tries to learn from the data it processes. It does not know how the indexes or the datasets are encrypted; it only runs search queries on the encrypted indexes and returns the results to the client. See the <a href="#threat-model">threat model</a>.</p></div></details>
<details><summary><span class="ev-faq__n">03</span><span>Which database does Findex Server use?</span></summary><div class="ev-faq__a"><p>Redis: for now, only Redis database is supported. From the server's perspective, only encrypted data is received and stored as-is. See <a href="database.html">Encrypt and index a dataset</a>.</p></div></details>
<details><summary><span class="ev-faq__n">04</span><span>How do users get access to an index?</span></summary><div class="ev-faq__a"><p>Through permissions on an Index ID. The user who creates an Index ID becomes its admin and can give other users the reader, writer or admin role. See <a href="authorization.html">User authorization</a>.</p></div></details>
</div>

<p class="ev-eyebrow">Factsheet</p>

## Encrypted search at scale

<div class="ev-factsheet">
<p>The Findex product sheet summarizes the features and performance of encrypted search.</p><ul class="ev-check"><li><strong>Secure exact search</strong> in encrypted databases</li><li><strong>Search by prefix or suffix</strong></li><li><strong>Massive, high-performance indexing</strong>: 8 microseconds per search, 12 microseconds per insert</li></ul>
<p class="ev-cta"><a class="ev-btn" href="https://eviden.com/sites/default/files/2026-10/Eviden-Data-Protection-Findex_EN.pdf">Download factsheet</a><a class="ev-btn" href="https://eviden.com/en/contact/experts">Speak with an expert</a></p>
</div>

<p class="ev-eyebrow">Discover</p>

## Other Eviden products

<div class="cards">
<a class="card" href="../key_management_system/index.html"><strong>Eviden KMS</strong><span>Open-source, scalable key management system, KMIP 1.x/2.x compliant</span></a>
<a class="card" href="../eviden_vm/index.html"><strong>Eviden VM</strong><span>Secure data in any running application in the cloud</span></a>
<a class="card" href="../eviden_ai/overview.html"><strong>Eviden AI</strong><span>Run AI models with built-in privacy and security features</span></a>
<a class="card" href="../eviden_enclave/overview.html"><strong>Eviden Enclave</strong><span>Protect algorithms and data in the cloud and on third-party premises</span></a>
<a class="card" href="../authentication_verifier/index.html"><strong>Authentication Verifier</strong><span>Login mechanisms and a consistent session check for API servers</span></a>
<a class="card" href="../key_management_system/kms_clients/index.html"><strong>Eviden CLI</strong><span>Command-line interface for the KMS and Findex Server</span></a>
<a class="card" href="../encrypt/covercrypt.html"><strong>Covercrypt</strong><span>Post-quantum encryption with access policies and traceable keys</span></a>
</div>

## Documentation

<div class="cards">
<a class="card" href="quick_start.html"><strong>Installation</strong><span>Multiple options are available to run the Findex server, including using…</span></a>
<a class="card" href="usage.html"><strong>Server command-line options</strong><span>Every option can also be set in the configuration file or through the…</span></a>
<a class="card" href="configuration.html"><strong>Configuration file</strong><span>The TOML configuration file, found in /etc/cosmian/findex_server.toml by…</span></a>
<a class="card" href="authentication.html"><strong>User authentication</strong><span>Two methods: OpenID Connect with JWT access tokens, or PKCS12 certificates.</span></a>
<a class="card" href="authorization.html"><strong>User authorization</strong><span>Once authenticated, users must have an authorization to an Index ID.</span></a>
<a class="card" href="database.html"><strong>Tutorials</strong><span>From the server's perspective, only encrypted data is received and stored as-is.</span></a>
</div>

## What is Findex?

Findex is a cryptographic protocol designed to make search queries on an untrusted cloud server securely.
Findex is concurrent and database-independent, allowing large database indexes to be outsourced securely
without compromising usability.

![Architecture client server](./images/Findex.svg)

Findex aims to solve the following problem:

!!! important
    How to securely recover the _location_ of an encrypted data matching a given _keyword_?

Findex has been published as a scientific paper in the IACR ePrint archive: <https://eprint.iacr.org/2024/1541>.

## What is Findex server?

Findex server is a high-performance, open-source server application written in Rust that implements the Findex protocol and offers a REST API to store encrypted indexes and perform search queries on them.  Findex Server mainly is an authentication layer and therefore all data-critical manipulations are performed by a database.

The server is designed to be used in conjunction with the [Eviden CLI](../key_management_system/kms_clients/index.md), a command-line interface that allows users to interact with the server.

### Threat Model

The threat model for Findex assumes that the cloud server is untrusted and may attempt to infer information from the encrypted indexes and search queries. However, the server is considered honest-but-curious, meaning it will follow the protocol correctly but will try to learn as much as possible from the data it processes. Findex is designed to protect against such adversaries by ensuring that no useful information about the plaintext data and the minimum of information is leaked during search queries.

!!! important
    Basically, the server does not know how are encrypted the indexes nor the datasets they contain. It can only perform search queries on the encrypted indexes and return the results to the client.

## Quick Start

For server side: [Findex server](./quick_start.md).

For client side: [Eviden CLI](./quick_start_client.md).

## Findex server

### Client-Side Encryption

Client-side encryption is a crucial aspect of the Findex protocol, ensuring that data remains secure even when stored on an untrusted server. In this model, all encryption and decryption operations are performed on the client side, meaning that the server only ever sees encrypted data and cannot infer any useful information from it.

```mermaid
architecture-beta
    service user(disk)[Client side encryption]

    group untrusted(cloud)[Cloud]

    service server(server)[Findex Server] in untrusted
    service db(database)[Database] in untrusted
    service kms(server)[KMS] in untrusted
    service db2(database)[Keys] in untrusted

    user:R -- L:server
    server:R <--> L:db
    user:R -- L:kms
    kms:R <--> L:db2
```

#### How It Works

1. **Data Encryption**: Before sending any data to the Findex server, the client encrypts the data using a secure encryption algorithm. This ensures that the plaintext data is never exposed to the server.

2. **Index Encryption**: Similarly, the indexes used for search queries are also encrypted on the client side. This prevents the server from learning anything about the content of the indexes.

3. **Search Queries**: When performing a search query, the client encrypts the search keyword and sends the encrypted query to the server. The server processes the query on the encrypted indexes and returns the encrypted results to the client.

4. **Data Decryption**: Upon receiving the encrypted results from the server, the client decrypts the data to obtain the plaintext results.

#### Benefits

- **Data Privacy**: Since the server only handles encrypted data, it cannot access the plaintext information, ensuring data privacy.
- **Security**: Client-side encryption protects against potential data breaches on the server, as the encrypted data would be useless to an attacker without the decryption keys.
- **Control**: Users retain full control over their encryption keys and can manage their own security policies.
- **Database Independence**: Findex server is designed to work with any database, as the encryption and decryption operations are performed independently of the underlying storage mechanism. It relies on state-of-the-art solutions like Redis and can therefore provide a strong data-persistence insurance. An identified issue in the existing SSE literature is that all schemes rely on ad-hoc server implementations, which increases the probability of bugs, crashes and data-loss. In comparison, Findex Server is "just" a glorified Redis, which is good.

By leveraging client-side encryption, Findex ensures that sensitive data remains secure and private, even when stored and processed on an untrusted server.

The Findex server, written in Rust and using the Actix-web framework, is a REST-API server used to store encrypted indexes and perform search queries on them. It is designed to be used in conjunction with the [Eviden CLI](../key_management_system/kms_clients/index.md), which is a command-line interface that allows users to interact with the server.

### Features

The server offers a REST API with the following functionalities:

- [User Authentication](./authentication.md)
- [User access authorization](./authorization.md)
- [Encrypted database and indexes](./database.md)
