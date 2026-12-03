---
slug: what-is-a-nas-and-what-is-it-for-at-home
title: What is a NAS, and what is it for at home?
summary: A NAS is a drive that lives on your home network. What it is, what it is for, how it differs from an external drive and the cloud, and where an old Android fits.
meta_title: What Is a NAS? A Plain-Words Guide for Home Use | DogNAS
meta_description: What a NAS is, what it is for at home, how it differs from an external hard drive and from the cloud, and what to check before you pick one.
pillar: storage
tags: [what is a nas, home nas, network storage, file server, nas server, home lab]
cover: assets/blog/what-is-a-nas/cover-en.webp
cover_alt: Illustration of a hard drive next to the DogNAS server screen
social_image: assets/blog/what-is-a-nas/social-en.jpg
cta: server
related: [nas-vs-android, home-nas, old-android-server, photos-3-2-1]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
A NAS (network-attached storage) is a drive that lives on your home network instead of being plugged into one computer. Phones, PCs and TVs on the same Wi-Fi can store and fetch files from it, with no cloud account in between. That is the whole idea; the rest of this page explains what it is good for, what it is not, and how to choose.

> [!takeaways]
> - A NAS is **storage on your network**: one place for files that every device at home can reach.
> - Compared with an external drive it is **shared and always on**; compared with the cloud it is **yours and has no monthly fee**, but you look after it.
> - **A NAS is not a backup.** It holds your files; an independent copy protects them.
> - You do not need a store-bought box: an **old Android** can do the basic job.

## What a NAS is, in plain words

Think of a hard drive with a small computer attached. The drive keeps the files; the small computer makes them available over the network, so any allowed device can open, save or delete them as if the drive were next to it. The "language" the devices use to talk is a file-sharing protocol, such as SMB or SFTP ([the four common ones, compared](/en/blog/sftp-vs-smb-nfs-webdav-home-nas/)).

## What a NAS is for at home

- **One place for the family's photos and videos,** instead of scattered across several phones.
- **Moving files between devices** without cables or messaging yourself.
- **Freeing space on a full phone,** once you have checked the files are on the NAS.
- **Keeping documents at home,** away from a monthly storage plan.
- **Receiving files from other devices,** such as cameras and scripts that can send over the network.

## NAS, external drive and cloud

| | External hard drive | NAS | Cloud storage |
|---|---|---|---|
| Where the files are | On a drive you plug in | On your home network | On a company's servers |
| Who can reach it | The computer it is plugged into | Every allowed device on the network | Any device with the account and internet |
| Monthly cost | None | None for the service | Usually a subscription above a free tier |
| Always available | Only while plugged in | While the NAS is on | While you have internet and an account |
| Who looks after it | You | You | The company |

None of the three is a backup by itself. [Photos without relying only on the cloud](/en/blog/keep-photos-without-relying-only-on-the-cloud/) explains how many copies, on what, and where.

## Kinds of NAS

- **A store-bought box** with one or more disks, usually with RAID and a web panel. It is the most complete option and the most expensive.
- **A PC you build or reuse,** with a NAS system. It is flexible and takes work and electricity.
- **A small board,** such as a single-board computer with a disk. It is cheap, and you are the one who sets it up.
- **An old Android phone or tablet** with a file-server app. It costs nothing if you already own one, and it has real limits. [Traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/) compares them honestly.

## What to check before choosing

1. **How much space you need,** counting photos and videos, which grow fastest.
2. **Which protocol your devices speak.** A Windows PC likes SMB; a phone app may only know one protocol.
3. **What RAID is, and is not.** RAID keeps the NAS running if a disk fails; it does not bring back a file you deleted, and it does not protect against fire or theft.
4. **Noise, heat and electricity,** since a NAS stays on all day.
5. **Access away from home.** Many NAS boxes offer it; it adds risk, so decide if you want it.

> [!warning]
> A NAS is storage, not a backup. Disks fail, files get deleted by mistake and homes have accidents. Keep an independent copy of what matters.

## Where DogNAS fits

DogNAS turns an **Android phone or tablet (7.0 or newer)** into a small file server on your home Wi-Fi. The honest summary:

- **It does:** keep and serve files at home, pair phones with a QR Code and a PIN, give each person a profile with their own folders, and be reached from a PC with an SFTP app.
- **It does not:** make RAID, combine disks, speak SMB, NFS or WebDAV, or work away from your home Wi-Fi.

For photos, documents and moving files at home, that is enough. For RAID, a Windows network drive or many people streaming at once, a store-bought NAS is the better tool.

## Frequently asked questions

?? Does a NAS need internet?
No. It works on your home network. Internet only matters if you choose to reach it from outside, which adds risk.

?? Is a NAS the same as the cloud?
No. A NAS is storage at home that you own and look after; the cloud is storage on a company's servers, usually paid beyond a free tier.

?? Do I need RAID?
Not to start. RAID helps the NAS keep running when a disk fails, but it is not a backup. An independent copy matters more.

?? Can an old phone be a NAS?
For files at home, yes, within limits. It has no RAID and depends on the device staying on. See [how to turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/).

?? What is the difference between a NAS and an external hard drive?
An external drive serves one computer at a time and only while plugged in. A NAS serves every allowed device on the network and stays on.

## Next step

If you have an old Android in a drawer, [this walkthrough](/en/blog/turn-old-android-into-file-server/) takes you from install to the first file. If you are still deciding, read [traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/).
