---
slug: put-usb-drive-hard-drive-on-wifi-network-android-otg
title: "Put a USB drive or hard drive on your Wi-Fi network with an old Android (OTG)"
summary: A USB flash drive or hard drive has no Wi-Fi, but an Android with OTG can share it with every device at home. What you need, the steps, our own numbers and the limits.
meta_title: USB Drive or Hard Drive on Wi-Fi with an Old Android (OTG) | DogNAS
meta_description: Make a USB flash drive or external hard drive reachable on your home Wi-Fi using an Android with USB OTG and DogNAS: what you need, the steps, real speeds and limits.
pillar: storage
tags: [usb drive on wifi, wireless hard drive, usb otg, flash drive android, external hard drive wifi, android nas, file server]
cover: assets/blog/usb-flash-drive-otg/cover-en.webp
cover_alt: Illustration of a hard drive next to the DogNAS server screen
social_image: assets/blog/usb-flash-drive-otg/social-en.jpg
cta: server
related: [old-laptop-hdd, raid-is-not-backup, old-android-server, tv-box-server, what-is-a-nas]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-04
updated: 2026-12-04
---
**A USB flash drive or hard drive has no Wi-Fi, but an Android phone with USB OTG can share it with every device at home.** The phone is the server and the drive is where it keeps the files; your other devices reach them over your home Wi-Fi. This page covers what you need, the steps, the numbers we measured on our own server and where it stops.

> [!takeaways]
> - **OTG** lets the phone act as the host for a USB device. Most phones have it, but not all.
> - On its own, Android only lets you **read and copy** from the drive. With **DogNAS**, the drive's folder is shared on your Wi-Fi.
> - **Our own server** keeps its files on a **500 GB hard disk** plugged into a Galaxy S20 FE. From a Mac on 5 GHz Wi-Fi, one large file moved at about **27 to 36 MB/s**.
> - It is **not a backup**, and a flash drive is not built for constant writing. Keep a second copy.

## What OTG is

USB OTG (*On-The-Go*) is what lets a phone be the "computer" for a USB device. Without it, the port only charges the phone and moves files to a PC. With it, the phone can read a flash drive, a card reader or an external disk.

Check yours before you buy anything: look at the phone's specifications, or plug in an adapter and a drive and see if the Files app shows it. Some basic phones do not support OTG.

## Flash drive or hard drive?

| | Flash drive | Hard drive or SSD in an enclosure |
|---|---|---|
| Space | Small to medium | Large (hundreds of GB or more) |
| Power from the phone | Usually enough | A hard disk may need a powered hub; an SSD draws less |
| Constant use | Not built for it | Better, especially an SSD |

For a small, occasional share, a flash drive is enough. For a family's photos and files, a hard drive or SSD is the better choice: [here is how to reuse an old laptop disk](/en/blog/reuse-old-laptop-hard-drive-as-storage/).

## What you need

- A **flash drive or external disk**. FAT32 and exFAT are the safest formats for Android; some devices also read NTFS, others do not. FAT32 cannot hold a single file larger than 4 GB.
- An **OTG adapter** that matches the phone's port (USB-C or micro-USB), or a drive with that plug.
- A **charger or powered hub**. The port is busy with the drive, so use an adapter that also takes power, or keep the phone charged beforehand.
- **DogNAS** on the Android that will be the server.

## How to put it on your Wi-Fi network

1. **Plug the drive in** with the OTG adapter and confirm the Files app shows it.
2. **Install DogNAS** and, in the first-run wizard, choose **"SD card or USB drive"**, then pick a folder on the drive.
3. **Tap Start.** The server now keeps its files on the drive.
4. **Pair a phone** with DogNAS Client using the profile's QR Code and PIN.
5. **Connect a computer** with an SFTP app. [This guide shows the fields in FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).

On Android 11 and newer, DogNAS may offer to allow access to all files so it writes straight to the folder instead of through Android's file picker. On an SD card or USB drive, each file is written once it has fully arrived.

## What we tested, and what we did not

- **In daily use:** our own home server, a Galaxy S20 FE, keeps its files on a 500 GB hard disk. On 5 GHz Wi-Fi, a Mac moved 1 GB in 31 s and 2 GB in 59 s when sending, and 2 GB in 66 s when downloading. [The full numbers are in the laptop hard drive guide](/en/blog/reuse-old-laptop-hard-drive-as-storage/). Each figure is a single run, so read it as a guide.
- **Tested:** a 128 GB USB drive on an Android TV box ([the full test](/en/blog/android-tv-box-as-home-server/)), and an Android 7 phone with an SD card.
- **Not tested by us yet:** a small flash drive on a phone through an OTG adapter. It uses the same drive option, but results depend on the phone, the adapter and the drive, so we do not promise a speed.

## Limits you should know

- **Wi-Fi only at home.** The drive is reachable on your home network, not from outside.
- **No network drive on Windows.** DogNAS speaks SFTP only, so a PC uses an SFTP app.
- **Power.** Some drives need more current than a phone's port gives. A powered hub is safer.
- **Space.** The Free plan manages up to 64 GB even if the drive is bigger; Pro, a one-time purchase, uses the whole drive.
- **Wear and speed.** Flash drives are slow at many small writes and are not made for non-stop use.
- **Unplugging.** Stop the server before you remove the drive.

> [!warning]
> A drive can fail or get lost without warning, and having it on Wi-Fi is not a backup. Keep a second copy of anything you cannot replace: [RAID is not a backup, and what to do instead](/en/blog/raid-is-not-a-backup-home-nas-without-raid/).

## Frequently asked questions

?? Can I plug a flash drive into any Android phone?
Only if the phone supports USB OTG and you have the right adapter. Many do, but not all.

?? Does the drive get its own Wi-Fi?
No. The phone running DogNAS is the server, and the drive holds the files. Other devices reach them through the phone over your home Wi-Fi.

?? Which format should the drive use?
FAT32 or exFAT are the safest. FAT32 cannot hold files over 4 GB. Some devices read NTFS, others do not.

?? Can I keep the phone charging at the same time?
Only with an adapter or hub that has a power input, because the drive uses the phone's only port.

?? How fast is it?
On our own server with a 500 GB hard disk and 5 GHz Wi-Fi, a Mac moved a single large file at about 27 to 36 MB/s. A flash drive on a phone depends on the drive, the adapter and the phone.

## Next step

If you have a drive and an old Android, start with [how to turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/). Wondering what the server is for? Read [what a NAS is and what it is for](/en/blog/what-is-a-nas-and-what-is-it-for-at-home/).
