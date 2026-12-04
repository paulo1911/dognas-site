---
slug: reuse-old-laptop-hard-drive-as-storage
title: Reuse an old laptop hard drive (or SSD) as a home NAS with an Android
summary: The disk left over from a laptop can become the storage of a private home server run by an old Android. What to check, what you need, the steps, power and limits.
meta_title: Reuse an Old Laptop Hard Drive as Home NAS Storage | DogNAS
meta_description: How to reuse an old laptop hard drive or SSD as home NAS storage with an Android: check the disk, USB enclosure, OTG, power, format, steps and limits.
pillar: reuse
tags: [laptop hard drive, reuse old hard drive, usb enclosure, usb otg, home nas, android nas, storage]
cover: assets/blog/old-laptop-hdd/cover-en.webp
cover_alt: Illustration of a hard drive next to the DogNAS server screen
social_image: assets/blog/old-laptop-hdd/social-en.jpg
cta: server
related: [old-android-server, usb-flash-drive-otg, nas-vs-android, home-nas, tv-box-server, sftp-clients]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-03
---
**Yes: the hard drive or SSD from an old laptop can be the storage of a home NAS run by an old Android.** Put the disk in a USB enclosure, plug it into an Android that supports USB OTG, tell DogNAS to keep its files there, and your other devices reach it over Wi-Fi. This page covers what to check on the disk, what you need, the steps, the power problem and the limits.

> [!takeaways]
> - A **2.5" laptop disk** in a **USB enclosure** works as a USB drive for the Android server, if the phone supports **OTG**.
> - **Check the disk first** and copy off anything still on it. An old disk can fail.
> - **Power** is the usual problem: a hard disk may need a **powered USB hub**; SSDs draw less.
> - It is **not a backup**, and DogNAS does not combine disks. On the Free plan it manages up to 64 GB; Pro uses the whole disk.

![DogNAS server with an external hard drive in a USB dock, accessed from the phone.](assets/photos/usb-drive.webp)

## Why reuse a laptop disk

When you swap a laptop's disk for an SSD, the old one usually goes into a drawer. It still works and may hold hundreds of gigabytes. If you already have the disk and an enclosure, the cost is almost zero, and you get far more room than an old phone's internal storage.

## Check the disk before you trust it

1. **Connect it to a PC** in the enclosure and see that it shows up and reads normally.
2. **Copy off anything you want to keep.** You will probably format it.
3. **Look at its health.** Free tools read the disk's SMART data; many reallocated sectors or read errors are a reason to use another disk.
4. **Remove your old data.** A quick format may not erase everything. If the disk held personal files, use a full format or an erase tool before it goes anywhere else.

## What you need

- A **2.5" laptop hard drive or SSD** that still works.
- A **USB enclosure or dock** that fits the disk's connection (most laptop disks are SATA; very old ones may be IDE).
- An **Android phone or tablet with USB OTG**, and the right OTG cable or adapter. [How OTG works, how to check yours, and the full walk-through for a USB drive or hard drive](/en/blog/put-usb-drive-hard-drive-on-wifi-network-android-otg/).
- **DogNAS** on that Android, which will be the server.
- A **powered USB hub**, if the disk will not spin up on the phone's power.

## Which format to use

Format the disk on a PC. **exFAT** is a good choice for a disk that holds large files, because it has no 4 GB file limit; **FAT32** is the most widely read but cannot hold a file bigger than 4 GB. Some Android devices also read **NTFS**, others do not, so test yours before you move data in.

## Step by step

1. Put the disk in the enclosure and confirm it shows up normally on a PC.
2. Connect the enclosure to the Android with the OTG cable (through the powered hub if needed).
3. In DogNAS, choose the USB drive as the place where files will be kept and tap Start.
4. Create the profiles and connect other devices with a QR Code and a PIN.
5. From a computer, use an SFTP app: [fields for FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).

From then on, the disk is your server's storage, reached over your home Wi-Fi.

## What we tested, and what we did not

- **In daily use:** our own home server, a Samsung Galaxy S20 FE, keeps its files on a 500 GB hard disk. We have not measured speed or wear over time, so treat it as a working example, not a benchmark.
- **Tested:** a 128 GB USB drive on an Android TV box. The first-run wizard offered it, and transfers ran at the same speed as the box's internal storage, so the disk was not the limit ([the full test](/en/blog/android-tv-box-as-home-server/)).
- **Measured:** the speed numbers in the next section.
- **Not measured:** how long a spinning disk lasts over time. Results depend on the device, the enclosure and the disk, so test before you rely on it.

## Hard disk or SSD?

An **SSD** draws less power, makes no noise and has no moving parts, which helps with a phone's port. A **hard disk** often holds more and is more likely to need a powered hub. In both cases the Wi-Fi and the Android are usually the bottleneck, not the disk.

## How fast is it? Our numbers

We measured our own server: a Samsung Galaxy S20 FE with a 500 GB hard disk, on a 5 GHz Wi-Fi 6 network (1,200 Mbps link). The client was a Mac with an SFTP client on the same 5 GHz network. Each figure is a single run, so read them as a guide, not a benchmark.

| Test | Time | Speed |
|---|---|---|
| Send 1 GB, alone | 31 s | 34.6 MB/s |
| Send 2 GB, alone | 59 s | 36.2 MB/s |
| Download 1 GB, alone | 39 s | 27.4 MB/s |
| Download 2 GB, alone | 66 s | 32.7 MB/s |
| Two 1 GB sends at once | 64 s in total | 17 to 18 MB/s each |
| Two 2 GB sends at once | 127 s in total | 17 MB/s each |
| 2 GB send and 2 GB download at once | 170 s in total | 18.1 and 13.1 MB/s |

![The DogNAS server screen on the Galaxy S20 FE while it receives a file: 2 clients, 29.7 MB/s.](assets/blog/old-laptop-hdd/server-receiving.jpg)

- **One file at a time:** a 1 GB file takes about half a minute to a little under a minute, and 2 GB about a minute.
- **Several at once:** the total stays near 35 MB/s and is shared among the transfers, so two at once take about twice as long each.
- **The phone and the app matter.** From a mid-range phone using the DogNAS Client on the same 5 GHz network, we saw about 5.6 MB/s sending and 3.5 to 4.3 MB/s downloading, so the speed you get depends on the device you use, not only on the server and the disk.

That is plenty for photos, documents and the occasional video. It is not the speed of a wired NAS, and an old phone on a weak Wi-Fi (2.4 GHz, far from the router) will be slower.

## Limits you should know

- **One disk, no redundancy.** DogNAS does not combine several disks into one volume and does not back up on its own.
- **Always on.** A spinning disk makes noise and heat, and wears out. Place the setup where that is fine.
- **Only on your home Wi-Fi,** and a PC uses an SFTP app, not a Windows network drive.
- **Space.** The Free plan manages up to 64 GB even if the disk is bigger. Pro, a one-time purchase with no subscription, uses the whole disk.
- **Unplugging.** Stop the server before you disconnect the disk.

> [!warning]
> An old disk can fail without warning. Keep an independent copy of anything you cannot replace: [the 3-2-1 rule at home](/en/blog/keep-photos-without-relying-only-on-the-cloud/).

## Is it worth it?

If you already have the disk and the enclosure, yes: the result is a server with plenty of room for the family. If you would buy everything new, compare with a NAS or an external SSD, and read [traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/) to decide.

## Frequently asked questions

?? Can I use any laptop disk?
Most 2.5" SATA hard drives and SSDs fit a USB enclosure. Check the connection first: very old laptops used a different one.

?? Do I need a powered hub?
Often for a hard disk, because a phone's port may not supply enough current. SSDs usually draw less.

?? Which format should I use?
exFAT for large files, or FAT32 if you do not have files over 4 GB. Some devices also read NTFS, others do not.

?? Is it faster than the phone's internal storage?
Do not count on it. In our TV box test the disk matched the internal storage, and the Wi-Fi and the device were the limit. On our own server with a 500 GB hard disk over 5 GHz Wi-Fi, a single large file moved at about 27 to 36 MB/s.

?? Can I plug several disks in and have one big volume?
No. DogNAS does not combine disks. Each one is separate storage.

## Next step

To set up the server, start with [how to turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/). New to the idea? Read [what a NAS is and what it is for](/en/blog/what-is-a-nas-and-what-is-it-for-at-home/).
