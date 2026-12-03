---
slug: copy-phone-photos-to-your-own-server-automatically
title: Copy your phone's photos to your own server automatically, with no cloud
summary: How DogNAS Client copies the photos and videos from your Android to a server of your own at home on a schedule, what it does and does not do, and how to turn it on.
meta_title: Copy phone photos to your own server, no cloud | DogNAS
meta_description: Photos filling your Android? DogNAS Client can copy new photos and videos to your own home server over Wi-Fi, with no cloud. How to set it up and what it does not do.
pillar: storage
tags: [photo copy, android photos, home server, no cloud, automatic copy, free up space]
tested: Moto e20 · Android 11 · DogNAS Client 1.2.0 copying to a DogNAS server 1.1.12 on a Moto G Play · 2026-12-02
cover: assets/blog/photo-auto-copy/cover-en.webp
cover_alt: Illustration of a phone with an arrow moving files out next to the DogNAS Client screen
social_image: assets/blog/photo-auto-copy/social-en.jpg
cta: client
related: [free-phone-space, photos-3-2-1, google-storage-full, old-android-server, whatsapp-media]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-02
published: 2026-12-02
updated: 2026-12-02
---
**DogNAS Client can copy the photos and videos from your Android to a DogNAS server at home by itself**, every few hours, over your Wi-Fi and with no cloud account in between. You choose which albums, turn the option on once, and new pictures are sent to your own server. It is a copy, not a safe: it adds files to the server and never deletes anything on your phone.

> [!takeaways]
> - Automatic copy is a **Pro** feature of DogNAS Client (one-time purchase, no subscription) and it is **Android only**. Sending files by hand stays free.
> - It runs about every 6 hours in the background, or when you tap "Back up now", and by default only on Wi-Fi.
> - It **never deletes** anything from the phone or the server and has **no restore**. You decide when to free space.
> - It is not a backup by itself. Keep a second copy of anything you cannot replace.

## What it does, in plain words

You pair your phone with a DogNAS server (an [old Android works as the file server](/en/blog/turn-old-android-into-file-server/)). In the Client you open **Backup**, pick the albums (or leave all of them), and turn on **Back up photos automatically**. From then on the phone checks every few hours whether there are pictures or videos the server does not have yet and sends them.

What you get:

- **One routine per DogNAS.** Each paired server has its own settings and its own counter.
- **Albums or folders.** Choose specific albums, or add ordinary folders (for example a camera app's folder). New files in them are copied to `Backup/<phone name>/<folder>` on your server.
- **Only what is new, if you want.** "Include photos already on the phone" decides whether the first run also sends the pictures you already have.
- **Conditions you control.** Wi-Fi only (default), only while charging, videos on or off.
- **A status screen** with the last run, how many files were copied and how many are waiting.

## Step by step

You need a DogNAS server at home, running, and DogNAS Client 1.2.0 or newer on the Android phone. Automatic copy needs the Pro plan; the rest of the Client is free.

1. **Pair the phone with the server.** Open DogNAS Client, tap Scan QR Code, point the camera at the server's QR Code and type the 4-digit PIN.
2. **Open Backup** from the DogNAS card on the Client home screen.
3. **Choose the albums first.** Tap Albums. Android asks for permission to read photos and videos: allow it. Pick the album you want, or leave "All albums".
4. **Decide about the photos already there.** Leave "Include photos already on the phone" on if you want the first run to send your existing library too.
5. **Turn on "Back up photos automatically".** Keep Wi-Fi only on unless you have a generous data plan.
6. **Tap "Back up now"** to run it once and see it work. The status shows the number of files copied.
7. **Check on the server.** Open the Client's file list, go into the destination folder and open a few files. For albums the default folder is called `Fotos do celular` (the name is in Portuguese whatever the app language), as in the screenshot below.

![DogNAS Client Backup screen with the automatic copy switch on, Wi-Fi only, photos and videos, and one album selected. The app is shown in English.](assets/blog/photo-auto-copy/settings-en.webp)

![The photos copied to the DogNAS server, listed as thumbnails in the Client's file explorer. The app is shown in English.](assets/blog/photo-auto-copy/grid-en.webp)

## What we tested, and what we did not

We ran this on real phones, with generated test pictures, never personal ones. The Client on a Moto e20 (Android 11) copied to a DogNAS server on a Moto G Play (Android 7.1). Earlier rounds also used a Moto G Play and a Moto G100 (Android 12) as phones: runs in the background with the app closed, several rounds chained together, no duplicates after reinstalling the app, resuming a partly sent file, and one unreachable server not blocking another.

**Not tested yet:** Android 14 and newer, a long run on battery without a charger, and a real unattended run every 6 hours. Manufacturers also limit background work: Android may delay a run by hours when the phone is idle or the battery is low. If you need it done now, tap "Back up now".

> [!warning]
> The first copy of a big library is spread over several runs: at most 300 files are queued per run, so thousands of photos take a few rounds. On old phones and slow Wi-Fi the speed is modest: in our tests a 2 GB video took about an hour between two old phones.

## Limits you should know

- **Same server and Wi-Fi.** The phone must reach the DogNAS. Away from home, the run ends as "not connected" and tries again later.
- **A picture saved again by another app is a new file.** It is copied again. If a file with the same name already exists on the server, both are kept (`photo (1).jpg`); nothing is replaced.
- **Edits.** A file you edit and save becomes a new version on the server; the old one stays.
- **No deleting, no restore.** The server may fill up: check the free space. To get a photo back on a phone, copy it from the Client by hand.
- **Android only.** On iPhone the Client does not copy photos by itself.
- **Free plan.** The Free plan manages up to 64 GB on the server. Pro unlocks the device's whole storage and, in the Client, this automatic copy.

## Using it to free up space

Copying is the first half of freeing space. Once you checked that your pictures are on the server, you can delete them from the phone yourself. Do not delete before you open a few files on the server and compare the counts. For the full routine see [how to free up space on Android](/en/blog/how-to-free-up-space-on-android/), and for WhatsApp media, [this guide](/en/blog/whatsapp-filling-your-phone-free-up-space/).

## It is a copy, not a safe

A server at home is one more place for your photos, not the only one. The disk can fail and the house can have a fire or a theft. The [3-2-1 rule for photos](/en/blog/keep-photos-without-relying-only-on-the-cloud/) explains how to keep a second copy elsewhere. If your cloud account is full, see [what to do when Google Photos is full](/en/blog/google-drive-photos-full-store-files-at-home/).

## Frequently asked questions

?? Do I need the cloud or an account?
No. The copy goes from your phone to your server over your home Wi-Fi. There is no account in between.

?? Does it delete my photos from the phone?
No. It only copies. Deleting is always up to you.

?? Is it free?
Sending files by hand is free. The automatic copy is part of Pro, a one-time purchase with no subscription.

?? Does it work on iPhone?
Not yet. Automatic copy is Android only.

?? Is this a backup?
It is a copy to a place you control. A backup also needs a second copy elsewhere, and DogNAS does not restore anything by itself.

## Summary

Install DogNAS on an old Android, pair your phone, pick the albums and turn on the automatic copy. Check the first run on the server, keep a second copy of what matters and delete from the phone only when you are sure. DogNAS Client is on Google Play.
