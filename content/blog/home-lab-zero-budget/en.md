---
slug: home-lab-zero-budget-old-android
title: A home lab on a zero budget: what an old Android can and cannot do
summary: An old Android is a free first node for a home lab: a private file server you reach over SFTP. What it teaches, what it cannot do and when to move up.
meta_title: Home Lab on a Zero Budget: An Old Android as First Node | DogNAS
meta_description: Start a home lab with the old Android you already own: what it does well (file server over SFTP), what it cannot do (containers, RAID, SMB) and when to move up.
pillar: reuse
tags: [home lab, homelab budget, old android, home server, sftp, file server]
cover: assets/blog/home-lab-zero-budget/cover-en.webp
cover_alt: Illustration of a phone with sparks of ideas next to the DogNAS server screen
social_image: assets/blog/home-lab-zero-budget/social-en.jpg
cta: server
related: [old-android-server, sftp-vs-smb, ip-changes-mdns, nas-vs-android]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
**You can start a home lab with the old Android in your drawer, at no cost, as long as you ask it for the right job: a private file server you reach over SFTP.** It teaches real skills (networking, SSH, scripts, backups) and it stops where containers, RAID and Windows network drives begin. This page lists both sides so you do not waste a weekend.

> [!takeaways]
> - **It does:** keep files at home, pair with a QR Code and a PIN, and answer SFTP from a PC, a script or a tool such as rclone.
> - **It does not:** run containers or virtual machines, combine disks (no RAID), speak SMB, NFS or WebDAV, or work away from your home Wi-Fi.
> - **It costs:** nothing if you already own the phone, a charger and your Wi-Fi.
> - **It is a first node, not a vault:** keep a second copy of anything you cannot replace.

## What a home lab is

A home lab is a corner of your network where you try things: a server, a script, a new way of storing files. You are there to learn, so breaking something is part of the plan. That is why an old Android is a fair starting point: it is free, quiet and hard to hurt.

## What an old Android can be in your lab

- **A file server.** [DogNAS turns it into one](/en/blog/turn-old-android-into-file-server/): choose where the files live and tap Start.
- **A target for your scripts.** Anything that speaks SFTP can send files to it: a script on a PC, a camera that uploads over the network or a tool such as rclone. [This guide shows the fields in FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).
- **A way to learn the basics.** You meet SSH and SFTP, you learn why [a server's IP changes and how to deal with it](/en/blog/home-server-ip-keeps-changing-android-mdns/), and you compare protocols with [SFTP, SMB, NFS and WebDAV side by side](/en/blog/sftp-vs-smb-nfs-webdav-home-nas/).

## What it cannot do

| You want to | Old Android with DogNAS |
|---|---|
| Keep and serve files at home | Yes |
| Receive files from a script or a camera over SFTP | Yes |
| Run containers or virtual machines | No, it is a file server |
| Mirror disks (RAID) or merge them into one volume | No |
| Show up as a Windows network drive (SMB) | No, you use an SFTP app |
| Reach it from outside your home | No, home Wi-Fi only |
| Run flat out for months without watching it | Not measured by us yet |

The last row is honest: we have not published a long unattended run, so we do not promise how a phone behaves on a charger for weeks. Batteries and heat are part of the design.

## Your first weekend, step by step

1. **Pick the phone.** Android 7.0 or newer, with a charger.
2. **Install the server** and choose where the files live (the device, an SD card or a USB drive with OTG).
3. **Pair a phone** with DogNAS Client by QR Code and PIN.
4. **Connect a computer** with an SFTP app and copy a folder over.
5. **Fix the address.** Reserve the phone's IP in your router so it stops moving.
6. **Try a script.** Use rclone or `sftp` to send a folder from a terminal.

That is a working lab for the price of a charger.

## When to move up

When you want containers, RAID, SMB or access from outside, an old PC or a store-bought NAS is the better tool: see [traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/). The Android does not go to waste: it can stay as a second, small node.

> [!warning]
> A lab is a place to break things, and a phone's storage can fail. Keep an independent copy of anything you cannot replace: [the 3-2-1 rule at home](/en/blog/keep-photos-without-relying-only-on-the-cloud/).

## Frequently asked questions

?? Can I run Docker on an old Android with DogNAS?
No. DogNAS is a file server, not a place to run containers or virtual machines. For those you need a PC or a small board.

?? Is an old Android enough for a first home lab?
For learning files, SFTP, addresses and scripts, yes. It is not enough for RAID, SMB or services that need to run all day with nobody watching.

?? Can I reach it from outside my home?
No. DogNAS works on your home Wi-Fi and does not offer remote access.

?? What does it cost?
Nothing if you already own the phone and a charger. A USB drive or an SD card is optional, for more space.

?? Do I need to know Linux?
No. DogNAS is set up in the app. An SFTP app or a terminal is only needed if you want to connect from a computer or script it.

## Next step

Start with [how to turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/). New to the idea? Read [what a NAS is and what it is for](/en/blog/what-is-a-nas-and-what-is-it-for-at-home/).
