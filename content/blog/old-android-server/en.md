---
slug: turn-old-android-into-file-server
title: Repurpose an old smartphone as network storage: turn an Android into a NAS server
summary: That phone or tablet sitting in a drawer can keep your home's photos, videos and documents over Wi-Fi, with no cloud and no monthly fee.
meta_title: Repurpose an Old Smartphone as Network Storage (NAS) | DogNAS
meta_description: Repurpose an old smartphone as network storage: step-by-step guide to turn an Android into a home NAS over Wi-Fi, with its limits, no cloud or monthly fee.
pillar: reuse
tags: [old android, file server, home nas, sftp, nas server, android nas]
cover: assets/blog/old-android-server/cover-en.webp
cover_alt: Illustration of a phone with Wi-Fi next to the DogNAS server screen
social_image: assets/blog/old-android-server/social-en.jpg
cta: server
related: [google-storage-full, android-nas-server, home-nas, old-phone-ideas, photo-auto-copy]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-14
---
**Yes, you can repurpose an old smartphone as network storage for your home.** An Android phone can be a home server for your files: it keeps photos, videos and documents and hands them to your other devices over Wi-Fi, with no cloud. It is not a full NAS: no RAID, no Windows network drive, and it should never be your only copy.

> [!takeaways]
> - **It can:** keep and serve files at home, pair with phones by QR Code and PIN, and be reached from a PC with an SFTP app.
> - **It cannot:** combine disks, act as an SMB/NFS/WebDAV drive, or work away from your home Wi-Fi.
> - **It needs:** Android 7.0 or newer, a charger and your home Wi-Fi.

Almost everyone has an old Android phone or tablet in a drawer. It still turns on, joins Wi-Fi and has plenty of storage. Instead of leaving it idle, you can turn it into a small file server for your home: a place to keep and reach photos, videos and documents over your network, with no cloud and no monthly fee.

This guide walks through the whole process with **DogNAS**, a free app that makes the device work as a file server on your local Wi-Fi network.

![An old Android, plugged in, running as a DogNAS server at home.](assets/photos/always-on.webp)
![A DogNAS server with an external hard drive in a USB dock, accessed from the phone.](assets/photos/usb-drive.webp)

## What is a NAS, and what is it for?

A **NAS** (network-attached storage) is a drive that lives on your home network, so phones and computers can store and fetch files without a cloud account. An old Android with DogNAS does that job: the device keeps the files and your other devices reach them over Wi-Fi.

What people use it for at home:

- Keep the family's photos and videos in one place at home, with no cloud subscription.
- Move files between a PC and a phone over Wi-Fi, in both directions.
- Free up space on a full phone, once you have checked that the files are on the server ([how to free up space on Android](/en/blog/how-to-free-up-space-on-android/)).
- Copy your phone's photos to the server on a schedule ([automatic photo copy](/en/blog/copy-phone-photos-to-your-own-server-automatically/), DogNAS Client Pro, Android).

## What you need

- A phone or tablet running **Android 7.0 or newer**, which will stay at home as the server.
- Your home Wi-Fi. The server and the devices that will reach your files must be on the same network.
- Room for the files: the device's internal storage, an SD card, or a USB drive or hard disk (USB drives need a device with USB OTG).
- A charger, because the server works best when plugged in.

## Step by step

1. **Install DogNAS on the old Android.** This is the device that will keep your files. The app is on Google Play.
2. **Choose where to keep the files** and tap Start. The server is now running on your home network.
3. **Create a profile for each person.** Each profile has its own PIN and folders, and nobody sees anyone else's files.
4. **Connect your phone.** On the server, generate the profile's QR Code. On the phone that will use the files, open DogNAS Client (or the lighter DogNAS Client Lite), point the camera at the QR Code and type the PIN.
5. **Use it every day.** Browse folders, upload photos and videos and download what you need over your home Wi-Fi.

To reach it from a computer you don't need a special app: DogNAS speaks SFTP, so programs such as FileZilla, WinSCP, Cyberduck and OpenSSH's `sftp` work.

## From a PC or Mac

DogNAS is reached over SFTP, not as a Windows network folder (SMB). On Windows, macOS or Linux, use a free SFTP app: the connection details are in the server's "How to connect your PC or iPhone" card, and [this guide shows how to fill them in on FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).

## Follow everything, no hassle

The server shows connected clients and transfer speed in real time. On the phone, DogNAS Client keeps the queue of uploads and downloads, and you reuse the old device in just a few minutes.

## How much space you get

On the Free plan, DogNAS manages up to 64 GB, with the Home profile plus 2 more profiles, and up to 3 paired devices. DogNAS Pro is a one-time purchase, with no subscription, and unlocks the device's whole storage. If you need more room, plug in an SD card or a USB drive.

## Repurposing a smartphone as network storage: what to expect

A phone is a small, quiet and low-power place to keep files, but it is not a purpose-built NAS drive. The limits that matter most:

- **Wi-Fi sets the speed.** Files travel over your home network, so a weak signal or a crowded router slows everything down. Put the phone near the router when you can.
- **Capacity is what the phone has.** Internal storage, plus an SD card or a USB drive if the device supports them. Several phones do not add up to one big drive: each one is its own server with its own files.
- **No RAID, no second copy.** If the storage fails, the files on it are gone. Keep an independent copy of anything you cannot lose ([the 3-2-1 rule](/en/blog/keep-photos-without-relying-only-on-the-cloud/)).
- **Android may stop background apps.** Some makers stop them to save battery, which can take the server offline.
- **It reaches your devices at home.** Away from your Wi-Fi it is not reachable.

If those limits are fine for photos, videos and documents, an old phone is a cheap place to start. If you need RAID or many people streaming at once, read [a traditional NAS or an Android server](/en/blog/traditional-nas-vs-android-server/) first.

## What to consider before you start

- **It depends on the device.** Some makers limit background apps to save battery. If the server stops on its own, check the device's battery settings and the compatibility requirements.
- **A disk can fail.** DogNAS keeps files in the storage you chose and does not make backups on its own. For important files, keep an independent copy.
- **Several disks don't become one.** Each disk is a separate storage; DogNAS does not combine several disks into a single volume.
- **Local network.** Access depends on your network setup and your DogNAS credentials. Files travel encrypted (SSH/SFTP) across your network, without going through a cloud.

## See how simple it is

Real screenshots of the app: the server running, the profile's QR Code and the files on the phone.

![DogNAS server online, with a transfer in progress](assets/shots/en/server-status.webp)
![Profile QR Code to connect the phone](assets/shots/en/server-qr.webp)
![DogNAS files in Client Lite](assets/shots/en/lite-files.webp)
![Server monitor: clients and speed in real time](assets/shots/en/server-monitor.webp)
![Transfer queue on the phone](assets/shots/en/lite-transfers.webp)

## Frequently asked questions

?? Can an old Android phone be a home server?
Yes, for files: photos, videos and documents kept at home and reached over Wi-Fi. For RAID, a Windows network drive or many people streaming at once, a real NAS is the better tool.

?? What can an old Android server not do?
It does not combine disks, does not speak SMB, NFS or WebDAV, and does not work outside your home Wi-Fi. It is also not a backup: keep an independent copy of what matters.

?? Do I need a cloud account or the internet?
No account. Your files travel over your home Wi-Fi between your own devices, with no cloud in between.

?? Can I reach it from a computer?
Yes, with an SFTP app such as FileZilla, WinSCP or Cyberduck. It does not show up as a Windows network drive.

?? Is an old phone enough, or do I need a real NAS?
For photos, documents and moving files at home, an old phone is enough. For RAID, many people streaming at once or containers, a real NAS is the better call: see [traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/).

?? Does the server have to stay plugged in?
It works best plugged in, and some makers stop background apps to save battery. If the server stops on its own, check the device's battery settings.

## Next step

Dig out the old Android, install the server and connect your phone. In a few minutes, that drawer becomes your home storage.

Keep reading: [other ways to repurpose an old Android phone](/en/blog/what-to-do-with-an-old-android-phone/), [NAS server on Android: the complete guide](/blog/android-nas-server-guide/), [home NAS without buying a NAS](/blog/home-nas-without-buying-a-nas/), [traditional NAS or Android server](/blog/traditional-nas-vs-android-server/), [Android TV box as a home NAS](/blog/android-tv-box-as-home-server/).

DogNAS is accessed over SFTP, not as a Windows network folder (SMB): see [what SFTP is](/blog/what-is-sftp-access-android-server/).
