---
slug: what-is-sftp-access-android-server
title: SFTP server on Android: what it is and how to set one up
summary: An SFTP server turns an Android phone into a private file server on your Wi-Fi. What it is, what you need, how to connect from a PC and a phone, and where it stops.
meta_title: SFTP Server on Android: Set One Up on an Old Phone | DogNAS
meta_description: What is SFTP, and how do you run an SFTP server on Android? What you need, how to connect with FileZilla, WinSCP or Cyberduck, and what it does not do.
pillar: sftp
tags: [sftp server android, sftp, ssh, filezilla, winscp, file server, nas server]
cover: assets/blog/sftp-explained/cover-en.webp
cover_alt: Illustration of a padlock next to the DogNAS server screen
social_image: assets/blog/sftp-explained/social-en.jpg
cta: server
related: [old-android-server, sftp-clients, sftp-vs-smb, ip-changes-mdns]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-14
---
An SFTP server on Android is an app that makes the phone answer file requests from other devices on your Wi-Fi, over an encrypted connection. Your files stay on the phone, and a PC, a Mac or another phone can list, upload, download and rename them with any SFTP app. DogNAS is that app: you install it on an old Android and it becomes a small private file server, with no cloud and no monthly fee.

> [!takeaways]
> - **SFTP** is file transfer over SSH: everything that travels on the Wi-Fi is encrypted.
> - On Android you need **an app that runs the server** (DogNAS) and **an SFTP app on the other device** (DogNAS Client on a phone; FileZilla, WinSCP or Cyberduck on a PC).
> - It works on **your home Wi-Fi**, and the server must be on.
> - It does **not** appear as a Windows network drive, and it is **not a backup**.

## What an SFTP server does

SFTP stands for *SSH File Transfer Protocol*. SSH is the protocol that opens an encrypted channel between two devices; SFTP uses that channel to list folders, send and fetch files, rename and delete them. The server is the device that keeps the files, and the client is the one that asks for them.

Despite the similar name, SFTP has no technical relation to FTP. FTP sends data and password without encryption by default; SFTP encrypts everything and needs only one port.

## Why use SFTP on a phone

An Android with a file server has to stay small, quiet and safe on a home network. SFTP fits that: one port to manage, encryption built in and free apps for every system. The price is that it does not show up as a folder under "Network" by itself. If that matters, [SFTP, SMB, NFS or WebDAV: which protocol for a home NAS](/en/blog/sftp-vs-smb-nfs-webdav-home-nas/) compares them honestly, including what DogNAS does not do.

## What you need

- An Android phone or tablet running **Android 7.0 or newer** to be the server.
- Your **home Wi-Fi**: the server and the devices that will use it must be on the same network.
- Room for the files: internal storage, an SD card, or a USB drive or hard disk (USB drives need a device with USB OTG).
- A **charger**: the server works best plugged in.

## How to set it up

1. **Install DogNAS on the Android that will be the server** and choose where the files will live.
2. **Tap Start.** The server is now answering on your Wi-Fi.
3. **Create a profile** for each person, each with its own PIN and folders.
4. **Connect the phone.** In DogNAS Client (or the lighter Client Lite), point the camera at the profile's QR Code and type the PIN.
5. **Connect the computer.** Open an SFTP app and use the details on the server's "How to connect your PC or iPhone" card: address, port, user and password. [This guide shows the fields in FileZilla, WinSCP, Cyberduck and rclone](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).

![Profile QR Code to connect the phone](assets/shots/en/server-qr.webp)
![Server monitor: clients and speed in real time](assets/shots/en/server-monitor.webp)
![DogNAS files in Client Lite](assets/shots/en/lite-files.webp)

## What you can do with it at home

- Keep photos, videos and documents in one place at home and open them from the phone.
- Move files between a PC and a phone over Wi-Fi, in both directions, with no cable.
- Receive files from cameras, NVRs and scripts that can send over SFTP.
- Copy folders with tools such as rclone or OpenSSH's `sftp`.

## How the connection is protected

- **Encrypted path.** SFTP runs over SSH, so other devices on the same Wi-Fi cannot read what travels.
- **The right server.** When you pair with the QR Code, the server's key is pinned, so the Client knows it is talking to your server.
- **One credential per device.** You can revoke a device at any time, and each profile only sees its own folders.
- **Not on the internet.** DogNAS is meant for your home Wi-Fi; it does not give you remote access.

Encrypting the path does not protect the phone itself. Use a PIN and a strong password, and revoke devices you no longer use.

## If it doesn't connect

- **The server stopped.** Some makers shut down background apps to save battery. Keep the phone plugged in and check its battery settings.
- **Wrong address.** The phone's address on the network can change after a router restart. [Why the IP changes and how to deal with it](/en/blog/home-server-ip-keeps-changing-android-mdns/) covers the three options.
- **Different networks.** The server and the device must be on the same Wi-Fi; a guest network or a phone on mobile data will not reach it.
- **Looking for a network drive.** The server is not under "Network" in Windows or Finder; open an SFTP app.

> [!warning]
> An SFTP server is not a backup. It only carries files, and a phone's storage can fail. Keep an independent copy of what matters.

## What it does not do

- It does not combine several disks into one volume and has no RAID.
- It does not speak SMB, NFS or WebDAV, so players and apps that only read those cannot use it.
- It does not work away from your home Wi-Fi.

If you need any of that, a traditional NAS is the better tool: see [traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/).

## Frequently asked questions

?? Can an Android phone really be an SFTP server?
Yes. With an app such as DogNAS on Android 7.0 or newer, the phone answers SFTP requests on your Wi-Fi and keeps the files in the storage you chose.

?? Do I need to open ports on the router?
No. DogNAS works inside your home network and does not need port forwarding.

?? Which app do I use on the computer?
Any SFTP app: FileZilla, WinSCP, Cyberduck or OpenSSH's `sftp`. The fields are in the [guide for each one](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).

?? Is SFTP the same as FTP?
No. FTP sends data without encryption; SFTP runs over SSH and encrypts the connection.

?? Does it work with the phone's screen off?
It depends on the device: some makers limit background apps to save battery. If the server stops on its own, check the battery settings.

## Next step

Dig out the old Android, install the server and connect your phone. The complete walkthrough is in [how to turn an old Android into a file server](/en/blog/turn-old-android-into-file-server/).
