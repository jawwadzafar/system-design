---
title: "Domain names, DNS and IP addresses"
slug: domain-dns-ip
type: start
stage: one-computer
summary: "A domain name is what people type. DNS turns it into the IP address of your server."
minutes: 3
status: published
fact_check: pass          # round 3, 2026-12-27, reviews/domain-dns-ip/fact-check-3.md
comprehension: pass       # round 3, 2026-12-27, reviews/domain-dns-ip/comprehension-3.md
last_reviewed: 2026-12-27
---

# Domain names, DNS and IP addresses

Before a client can send your server anything, it needs the server's address. People type a name; the network needs a number.

![The client asks a DNS resolver for a name, the resolver asks the domain's DNS server, the address comes back, and the client sends its request to the server.](../assets/start/picture-2.svg)

## IP address

An **IP address** is the number of a device on a network (a group of devices that can send each other messages). A common kind, IPv4, looks like `203.0.113.10`. A newer, longer kind is called IPv6.

- A **public IP address** can be reached from anywhere on the internet. Your server needs one.
- A **private IP address** works only inside one network, such as your home Wi-Fi. Your laptop usually has one of these.

## Domain name

A **domain name** is the name people type, such as `yourbakery.example`. (`.example` is reserved for examples.) You register it with a **registrar**, a company that registers names for you; you pay yearly to keep the right to use it. You can add names under it. `www.yourbakery.example` is one, called a **subdomain**.

## DNS

The **Domain Name System** stores which address belongs to which name. Each entry is a **DNS record**. An **A record** connects a name to an IPv4 address:

```
www.yourbakery.example   A   203.0.113.10
```

One lookup goes like this:

1. The client asks a **DNS resolver**, a server that does lookups for you. Your internet provider usually runs one.
2. The resolver asks other DNS servers until it reaches the one that holds your domain's records. Your registrar or another company you choose runs that one, and you edit your records on its website.
3. That server answers with the A record.
4. The resolver passes the address to the client.
5. The client sends its request to `203.0.113.10`.

Resolvers and clients keep answers for a while, so later requests often skip the lookup. Keeping a copy to reuse is called **caching**. If you change a record, some people still reach the old address until their copy expires.

## localhost and ports

While you build an app on your laptop, its address often looks like `localhost:3000`.

- `localhost` is a name that always means "this device".
- A **port** is a number that picks one program on a computer. Here it is `3000`.

So a customer who opens `localhost:3000` is asking their own phone, not your laptop.

Public sites usually show no port. An address starting `https` (web traffic that is scrambled so others cannot read it) uses port 443 unless another number is written.

## The limit

The client can now find the server. It still has to say what it wants, in a form the server understands. Page 3 covers how they talk.

## Try it on your app

Ask your AI: "What address do people use to open my app? If it has a domain name, which DNS records point to my server, and where can I see them?"

## Go deeper

[Book 1, step 9: What happens to one request?](../blocks/one-request.md) follows the lookup and the connection in much more detail.

## Sources

| Source | Access | Used for |
|---|---|---|
| [MDN: What is a domain name?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name) | partial read | Domain names, registrars, DNS lookup, caching of answers |
| [Zero to Prod: Networks from zero](https://jawwadzafar.github.io/zero-to-prod/learn/foundations/networks-from-zero) | partial read | IP addresses, private and public, ports, localhost, the DNS resolver and A records |
| [RFC 1034: Domain names, concepts](https://www.rfc-editor.org/rfc/rfc1034) | partial read | Resolvers and the servers that hold a domain's records |
| [RFC 2606: Reserved names](https://www.rfc-editor.org/rfc/rfc2606) | partial read | `.example` is reserved |
