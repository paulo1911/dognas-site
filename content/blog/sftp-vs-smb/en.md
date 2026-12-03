---
slug: sftp-vs-smb-nfs-webdav-home-nas
title: SFTP vs SMB vs NFS vs WebDAV: which protocol for a home NAS
summary: The four ways a home NAS shares files, in plain words: what each is good at, where it falls short and what DogNAS uses.
meta_title: SFTP vs SMB vs NFS vs WebDAV for a Home NAS | DogNAS
meta_description: SFTP, SMB, NFS or WebDAV for a home NAS? A short comparison of what each protocol does, where it fits and which one DogNAS uses.
pillar: sftp
tags: [sftp, smb, nfs, webdav, nas protocols, home nas, home lab]
cover: assets/blog/sftp-vs-smb/cover-en.webp
cover_alt: Illustration of a NAS box facing a phone next to the DogNAS server screen
social_image: assets/blog/sftp-vs-smb/social-en.jpg
cta: server
related: [sftp-explained, sftp-clients, nas-vs-android]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
A NAS is only useful if your devices can talk to it, and the "language" they use is the file-sharing protocol. There are four you will meet at home: SMB, NFS, WebDAV and SFTP. This page explains each one in a few lines, says where it fits and tells you which one DogNAS uses, limits included.

> [!takeaways]
> - **SMB** is the Windows network folder: easiest to browse from a PC, built for a trusted home network.
> - **NFS** is the Linux and Unix favourite: fast and light, with little built-in security.
> - **WebDAV** works over the web, so a browser or an app can use it: handy, slower with many small files.
> - **SFTP** runs over SSH: encrypted, one port, and any SFTP app can use it. **DogNAS uses SFTP only.**

## The four protocols in plain words

**SMB** (also called CIFS or "Windows file sharing") is what makes a shared folder appear under "Network" in Windows, and it also works on Mac and Linux. It is the default choice on most store-bought NAS boxes because you open it like any other folder. Use it only inside your own network.

**NFS** comes from Unix and Linux. A server folder gets *mounted*, so it looks like a local directory. It is quick and light, which is why home-lab people like it for containers and media, but it trusts the network by default and is not a natural fit for Windows.

**WebDAV** is file access over HTTP, the protocol of the web. That is why many apps and some browsers can use it, and why it is easy to put behind a web address. It tends to be slower than the others when there are lots of small files.

**SFTP** is the file-transfer part of SSH, the same encrypted channel used to administer servers. It needs one port, encrypts everything and has free apps for every system. What it does not do is appear as a network drive by itself: you open an app, connect and copy.

## Side by side

| | SMB | NFS | WebDAV | SFTP |
|---|---|---|---|---|
| Looks like a normal folder | Yes, on Windows, Mac and Linux | Yes, on Linux and Mac | Sometimes, depends on the app | No, you use an app |
| Encrypted by default | Depends on version and settings | No (basic setups) | Only if served over HTTPS | Yes |
| Best on | Home PCs | Linux, containers, media | Web apps | Phones, any system, scripts |
| Ports to manage | Several | Few | Web ports | One |
| Typical home use | Browse and play files from a PC | Linux and home-lab setups | Apps that expect a web address | Send and fetch files safely |

## So which one should you use?

- You want a folder that appears in Windows Explorer: **SMB**.
- You run Linux machines or containers: **NFS**.
- An app you already use only speaks web addresses: **WebDAV**.
- You want something small and encrypted that works from a phone, a PC or a script: **SFTP**.

Many store-bought NAS boxes offer several at once. A phone running a file server is simpler, and that is a trade-off, not a flaw.

## What DogNAS uses, and what that means

DogNAS speaks **SFTP and nothing else**: no SMB, no NFS and no WebDAV. In practice:

1. On the phone, use DogNAS Client (it pairs with a QR Code and a PIN).
2. On a PC or Mac, use a free SFTP app such as FileZilla, WinSCP or Cyberduck. The steps are in [how to access DogNAS with FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).
3. The server does not show up under "Network" in Windows or Finder, and it is reachable on your home Wi-Fi, not from the internet.

> [!warning]
> If you need a Windows network drive, a media player that only reads SMB or NFS, or RAID, a traditional NAS is the better tool. The comparison is in [traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/).

For photos, documents and moving files between a phone and a computer, SFTP is enough, and an old Android you already own does the job. [What SFTP is](/en/blog/what-is-sftp-access-android-server/) explains the protocol in more depth.

## Frequently asked questions

?? Is SFTP the same as FTP?
No. FTP sends data without encryption; SFTP runs over SSH and encrypts the connection. They share part of the name and little else.

?? Can I map an SFTP server as a Windows drive?
Not with Windows alone. Some third-party tools can, but they are outside DogNAS, and the simplest path is a regular SFTP app.

?? Is SMB insecure?
Not by itself, but old versions had known problems and it is meant for a trusted local network. Keep it off the internet and use a current version.

?? Is a NAS protocol a backup?
No. A protocol only decides how files travel. Keep an independent copy of what matters.

Next step: [turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/) or see [a home NAS without buying a NAS](/en/blog/home-nas-without-buying-a-nas/).
