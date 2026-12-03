---
slug: home-server-ip-keeps-changing-android-mdns
title: Home server on Android: why the IP keeps changing, and how to fix it
summary: Why a phone running a home server gets a new address, and three ways to cope: a router reservation, a fixed IP on the phone, or discovery by name (mDNS).
meta_title: Home Server IP Keeps Changing: DHCP Reservation and mDNS | DogNAS
meta_description: Your home server stopped connecting after a router restart? Why the IP changes and how a DHCP reservation, a static IP or mDNS discovery fix it on Android.
pillar: sftp
tags: [dhcp, static ip, mdns, home server, android server, home lab]
tested: DogNAS server 1.1.12 on an EASYTECH E13 (Android 7.0) × DogNAS Client 1.2.0 on a Samsung Galaxy A01 Core (Android 10) · 2026-12-03
cover: assets/blog/ip-changes-mdns/cover-en.webp
cover_alt: Illustration of a house with a storage box next to the DogNAS server screen
social_image: assets/blog/ip-changes-mdns/social-en.jpg
cta: server
related: [sftp-clients, sftp-vs-smb, old-android-server]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
You set up a home server on an old Android, everything worked, and a few days later your computer cannot find it. Nothing is broken: the phone's address on your network changed. This page explains why that happens and the three ways to deal with it, including what we tested with DogNAS.

> [!takeaways]
> - Your router hands out addresses (DHCP) and may give the phone a new one after a restart or a long absence.
> - The most reliable fix for a PC or any SFTP app is a **DHCP reservation** in the router: the phone always gets the same address.
> - A **fixed IP on the phone** also works, with one rule: pick an address outside the router's DHCP range.
> - **mDNS discovery** lets an app find the server by name instead of by address. The DogNAS Client uses it; SFTP apps on a PC do not.

## Why the address changes

Every device on your Wi-Fi needs an IP address, and the router assigns them from a pool, usually for a limited time (a "lease"). When the lease runs out, or the router restarts, or the phone leaves the network for a while, the router may hand it a different address. A program that saved the old one keeps knocking on a door where nobody lives.

## Three ways to deal with it

### 1. DHCP reservation in the router

You tell the router: "this device (by its hardware address) always gets this IP." It is the cleanest option because the phone itself is not changed. The menu name varies by brand ("DHCP reservation", "static lease", "address binding"). Use it when you reach the server from a computer with FileZilla, WinSCP or Cyberduck, as in [how to access DogNAS with FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).

### 2. A fixed IP on the phone

In the phone's Wi-Fi settings, open the network's advanced options and set the IP to static, with the address, the gateway (your router) and the prefix length. Two cautions:

1. Pick an address **outside** the router's DHCP range, or two devices may end up with the same one.
2. A wrong gateway or prefix cuts the phone off the network; if that happens, switch it back to automatic.

We set this on the test server (an Android 7 phone) and the new address took effect in a few seconds. It works, but you now manage an address by hand, and that is why many people prefer the router reservation.

### 3. Discovery by name (mDNS)

mDNS is the system behind Bonjour and Avahi: devices announce themselves on the local network ("I am a printer", "I am a server") and others find them without a central list. The DogNAS server announces itself this way. When the address saved in the DogNAS Client stops answering, the Client looks for the server on the network, matches it by its identifier and reconnects.

What it does **not** do: it does not help FileZilla, WinSCP or any other SFTP app on a computer, because they do not use that announcement. It is also "best effort": networks that block device-to-device traffic, such as many guest networks or Wi-Fi extenders with isolation, can stop it.

## What we tested

We paired a DogNAS Client (Android 10) with a server (Android 7) and then changed the server's IP from one address to another on the same Wi-Fi, so the address saved in the Client no longer answered.

| | Result |
|---|---|
| Client opened the server's files with no re-pairing | Yes |
| Time from opening the app to "Connected", server at the saved address | about 6.5 to 7 s |
| Same, server at a new address | about 6.3 to 7.3 s |

The times include starting the app and the measuring tool, so read them as "no noticeable difference", not as exact numbers. It was one pair of devices on one home network. We did **not** test a guest network, a router with multicast blocked or an iPhone.

> [!warning]
> This only makes the DogNAS Client find the server again. For a computer, use a reservation or a fixed IP, and keep an independent copy of what matters: none of this is a backup.

## Which one should you pick?

- You use the server from a **computer** too: DHCP reservation.
- You only use the **phone**: nothing to do, the Client reconnects on its own in a normal home network.
- Your router has no reservation option: fixed IP on the phone, outside the DHCP range.

Next step: [turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/), or see [SFTP vs SMB vs NFS vs WebDAV](/en/blog/sftp-vs-smb-nfs-webdav-home-nas/) to understand why a computer needs an SFTP app.

## Frequently asked questions

?? Will the address change again after I reserve it?
No, as long as the reservation stays in the router. If you reset the router to factory settings, create it again.

?? Is mDNS the same as a ".local" name?
They are related, but we did not test connecting to the server by a ".local" name, so we do not promise it.

?? Does this work outside my home?
No. Everything here is about the home Wi-Fi: the computer, the phone and the server on the same network.

?? Does the server need to stay plugged in?
It works best plugged in; if it stops on its own, check the phone's battery settings.
