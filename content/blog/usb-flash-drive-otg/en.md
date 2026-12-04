---
slug: use-usb-flash-drive-android-otg-wifi-network-drive
title: USB flash drive on Android: how OTG works and how to put it on your Wi-Fi network
summary: An Android with USB OTG can read a flash drive, and DogNAS can keep its files on it so other devices reach it over Wi-Fi. What you need, the steps and the limits.
meta_title: USB Flash Drive on Android (OTG) and on Your Wi-Fi Network | DogNAS
meta_description: How to use a USB flash drive on Android with OTG, and how to make it reachable on your home Wi-Fi with DogNAS: what you need, the steps and the limits.
pillar: storage
tags: [usb flash drive android, otg, usb otg, flash drive on wifi, pen drive, android nas, file server]
cover: assets/blog/usb-flash-drive-otg/cover-en.webp
cover_alt: Illustration of a hard drive next to the DogNAS Client Lite screen
social_image: assets/blog/usb-flash-drive-otg/social-en.jpg
cta: server
related: [old-laptop-hdd, old-android-server, tv-box-server, what-is-a-nas]
status: review
translation_review: reviewed
created: 2026-12-03
updated: 2026-12-03
---
**An Android phone that supports USB OTG can read a flash drive, and with DogNAS the files on it become reachable by your other devices over your home Wi-Fi.** The flash drive does not get a Wi-Fi chip: the phone is the server, and the drive is where it keeps the files. This page explains OTG, what you need, the steps and where it stops.

> [!takeaways]
> - **OTG** lets the phone act as the host for a USB device, such as a flash drive. Most phones have it, but not all.
> - On its own, Android lets you **read and copy** from the drive. With **DogNAS**, the drive's folder is shared on your Wi-Fi.
> - You need an **OTG adapter** (or a flash drive with a USB-C or micro-USB plug) and a **charger** for the phone.
> - It is **not a backup**, and a flash drive is not built for heavy, constant writing. Keep a second copy.

## What OTG is

USB OTG (*On-The-Go*) is what lets a phone be the "computer" for a USB device. Without it, the port only charges the phone and moves files to a PC. With it, the phone can read a flash drive, a card reader or an external disk.

Check yours before you buy anything: look at the phone's specifications, or plug in an adapter and a drive and see if the Files app shows it. Some basic phones do not support OTG.

## What you need

- A **flash drive**. FAT32 and exFAT are the safest formats for Android; some devices also read NTFS, others do not. FAT32 cannot hold a single file larger than 4 GB.
- An **OTG adapter** that matches the phone's port (USB-C or micro-USB), or a flash drive with that plug.
- A **charger**. The port is busy with the drive, so use an adapter or hub that also takes power, or keep the phone charged beforehand.
- **DogNAS** on the Android that will be the server.

## How to put the flash drive on your Wi-Fi network

1. **Plug the drive in** with the OTG adapter and confirm the Files app shows it.
2. **Install DogNAS** and, in the first-run wizard, choose **"SD card or USB drive"**, then pick a folder on the drive.
3. **Tap Start.** The server now keeps its files on the flash drive.
4. **Pair a phone** with DogNAS Client using the profile's QR Code and PIN.
5. **Connect a computer** with an SFTP app. [This guide shows the fields in FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).

On Android 11 and newer, DogNAS may offer to allow access to all files so it writes straight to the folder instead of through Android's file picker. On an SD card or USB drive, each file is written once it has fully arrived.

## What we tested, and what we did not

- **Tested:** a 128 GB USB drive on an Android TV box. The first-run wizard offered it, and transfers ran at the same speed as the box's internal storage ([the full test](/en/blog/android-tv-box-as-home-server/)). We have also run the server on an Android 7 phone with an SD card.
- **Not tested by us yet:** a phone with an OTG adapter and a flash drive. It uses the same drive option, but results depend on the phone, the adapter and the drive, so we do not promise a speed.

## Limits you should know

- **Wi-Fi only at home.** The drive is reachable on your home network, not from outside.
- **No network drive on Windows.** DogNAS speaks SFTP only, so a PC uses an SFTP app.
- **Power.** Some drives need more current than a phone's port gives. A powered hub is safer.
- **Wear and speed.** Flash drives are slow at many small writes and are not made for non-stop use. For a bigger or always-on setup, [an old laptop disk in a USB enclosure](/en/blog/reuse-old-laptop-hard-drive-as-storage/) is sturdier.
- **Unplugging.** Stop the server before you remove the drive.

> [!warning]
> A flash drive is easy to lose and can fail without warning. Keep a second copy of anything you cannot replace.

## Frequently asked questions

?? Can I plug a flash drive into any Android phone?
Only if the phone supports USB OTG and you have the right adapter. Many do, but not all.

?? Does the flash drive get its own Wi-Fi?
No. The phone running DogNAS is the server, and the drive holds the files. Other devices reach them through the phone over your home Wi-Fi.

?? Which format should the drive use?
FAT32 or exFAT are the safest. FAT32 cannot hold files over 4 GB. Some devices read NTFS, others do not.

?? Can I keep the phone charging at the same time?
Only with an adapter or hub that has a power input, because the drive uses the phone's only port.

?? Is it faster than the phone's internal storage?
Do not count on it. In our TV box test, a USB drive matched the internal storage; a flash drive on a phone depends on the drive, the adapter and the phone.

## Next step

If you have a drive and an old Android, start with [how to turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/). Wondering what the server is for? Read [what a NAS is and what it is for](/en/blog/what-is-a-nas-and-what-is-it-for-at-home/).
