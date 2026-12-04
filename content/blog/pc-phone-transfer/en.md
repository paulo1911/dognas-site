---
slug: transfer-files-between-pc-and-phone-over-wifi
title: How to transfer files between your PC and phone over Wi-Fi, no cable
summary: Cable, cloud, apps or a server of your own at home: the ways to move files from PC to phone and back, and when each one is worth it.
meta_title: Transfer files between PC and phone over Wi-Fi | DogNAS
meta_description: How to move files from PC to phone and from phone to PC over Wi-Fi, with no cable and no cloud: a comparison of the methods and a walkthrough with DogNAS.
pillar: storage
tags: [transfer files, pc and phone, wi-fi, sftp]
cover: assets/blog/pc-phone-transfer/cover-en.webp
cover_alt: Illustration of a computer and a phone exchanging files next to the DogNAS Client Lite screen
social_image: assets/blog/pc-phone-transfer/social-en.jpg
cta: both
related: [old-android-server, home-nas, free-phone-space, old-laptop-hdd, raid-is-not-backup]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-04
---
**You can move files between your PC and your phone over your home Wi-Fi, with no cable and no cloud, by keeping a small server at home that both reach.** On our own server, a Mac on 5 GHz Wi-Fi sent a 2 GB file in about a minute. This page compares the usual ways, shows the numbers we measured and explains the DogNAS way, including what it cannot do.

> [!takeaways]
> - A **cable** is fastest but needs the cable. The **cloud** needs internet and your account space. **Browser apps** need to be opened every time.
> - **A server at home** (an old Android with DogNAS) is set up once and then the PC and the phone both reach the same folders over Wi-Fi.
> - **Our measurements** (Mac, 5 GHz Wi-Fi, a Galaxy S20 FE server): 1 GB in 31 s and 2 GB in 59 s sending, 2 GB in 66 s downloading. From a mid-range phone with the Client, we saw about 5 to 6 MB/s.
> - The PC needs an **SFTP app**, DogNAS does not show up as a Windows network drive, and it is **not a backup**.

## The most common ways

| Way | Good | Not so good |
|---|---|---|
| USB cable | Fast, no network needed | You need the cable, the permission on the phone and the devices side by side |
| Cloud service | Works anywhere | Uses internet and account space, and the file goes through third-party servers |
| App that opens the phone in the PC's browser | No cable | You open the app every time, and the connection often drops when the screen turns off |
| Bluetooth or Wi-Fi Direct | Fine for small one-off files | Slow for big files and it varies a lot between devices |
| **A file server at home** | Set up once, then always there for every device | Needs a device that stays on, and an SFTP app on the PC |

## How to do it with DogNAS

DogNAS turns an Android phone or tablet (7.0 or newer) into a file server on your home Wi-Fi. The PC and the phone reach the same folders, and files travel encrypted (SSH/SFTP) across your network, without going through a cloud.

1. **Install the server** on the Android that will keep the files and tap Start.
2. **Create a profile** for yourself, with its own PIN and folders.
3. **On the phone,** open DogNAS Client (or the lighter DogNAS Client Lite), point the camera at the profile's QR Code and type the PIN. Upload and download files from the transfer queue.
4. **On the PC,** open an SFTP app such as FileZilla, WinSCP or Cyberduck and use the connection details the server shows on its "how to connect your PC or iPhone" screen. [The fields for each app are in this guide](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/). Drag files between the windows.

What you put on the server from the PC shows up on the phone, and what the phone uploads shows up on the PC. It works both ways, but it is not synchronisation: nothing copies on its own unless you set the Client's automatic photo copy, and nothing is deleted for you.

![Transfer queue on the phone](assets/shots/en/lite-transfers.webp)
![Profile QR Code to connect the phone](assets/shots/en/server-qr.webp)
![Server monitor: clients and speed in real time](assets/shots/en/server-monitor.webp)

## How fast is it? What we measured

We measured our own server: a Samsung Galaxy S20 FE with a 500 GB hard disk, on 5 GHz Wi-Fi 6 (a 1,200 Mbps link). The PC side was a Mac with an SFTP client on the same network. Each figure is a single run, so read it as a guide.

| Test | Time | Speed |
|---|---|---|
| Send 1 GB from the Mac | 31 s | 34.6 MB/s |
| Send 2 GB from the Mac | 59 s | 36.2 MB/s |
| Download 2 GB to the Mac | 66 s | 32.7 MB/s |
| Send 1 GB from a mid-range phone, using the Client | about 3 min | about 5.6 MB/s |

The speed depends on the phone you use and on your Wi-Fi: an old phone on 2.4 GHz Wi-Fi, far from the router, will be much slower. [More numbers, including several transfers at once, are in the laptop hard drive guide](/en/blog/reuse-old-laptop-hard-drive-as-storage/).

## What to consider

- **Same network.** The PC and the phone must be on the home Wi-Fi, just like the server.
- **An SFTP app on the PC.** DogNAS speaks SFTP only, so Windows does not show it as a network drive.
- **Server on.** The device has to stay on and connected; some makers limit background apps, so check the requirements.
- **Space.** The Free plan manages up to 64 GB; Pro, a one-time purchase, has no cap.
- **Backup.** DogNAS keeps files in the storage you chose and does not back up on its own. Keep an independent copy of what matters: [RAID is not a backup, and what to do instead](/en/blog/raid-is-not-a-backup-home-nas-without-raid/).

## When it is worth it

If you move files between devices once in a while, a cable does the job. If you do it all the time, or want the whole family to reach the same folders, a server of your own at home saves time and cloud space. To see what else it does, read [how to turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/).

## Frequently asked questions

?? Do I need a cable for the first setup?
No. You install the apps, scan a QR Code and type a PIN. Everything runs over your home Wi-Fi.

?? Can I move files from the PC to the phone and back?
Yes, both ways, through the server's folders. It is not synchronisation, so nothing is copied or deleted unless you do it.

?? Does it work away from home?
No. DogNAS is for your home Wi-Fi.

?? Why not just use the cloud?
The cloud works anywhere, but uses internet, takes space in your account and sends the file through third-party servers. A server at home keeps the files on a device you own.
