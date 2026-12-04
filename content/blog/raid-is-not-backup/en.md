---
slug: raid-is-not-a-backup-home-nas-without-raid
title: "RAID is not a backup: why a home server without RAID can still be safe"
summary: RAID keeps a server running when a disk dies. It does not protect you from deleting a file, a fire or a theft. What to do instead, and where DogNAS stands.
meta_title: RAID Is Not a Backup: A Home Server Without RAID | DogNAS
meta_description: RAID is not a backup. What it protects against, what it does not, and how to keep copies of your files at home without RAID, using a second drive and the 3-2-1 rule.
pillar: storage
tags: [raid is not a backup, raid vs backup, 3-2-1 rule, home nas, backup at home, android nas]
cover: assets/blog/raid-is-not-backup/cover-en.webp
cover_alt: Illustration of a NAS box facing a phone next to the DogNAS server screen
social_image: assets/blog/raid-is-not-backup/social-en.jpg
cta: server
related: [photos-3-2-1, home-nas, nas-vs-android, old-laptop-hdd, what-is-a-nas]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-04
published: 2026-12-04
updated: 2026-12-04
---
**RAID is not a backup.** RAID keeps your files available when one disk fails. A backup keeps a separate copy you can go back to when something else goes wrong: a deleted folder, a virus, a power surge, a fire or a theft. A home server with no RAID and a good backup habit is safer than a RAID box with nothing behind it.

> [!takeaways]
> - **RAID protects against one thing:** a disk dying while the others keep working.
> - **It does not protect against:** deleting or overwriting a file, ransomware, a fault in the box, fire, flood or theft. A mistake is copied to every disk at once.
> - **DogNAS has no RAID.** It stores your files on one disk, so the second copy is your job, and it is simple to do.
> - **The habit that works:** keep at least **two copies on different drives**, and one of them **outside the house**. That is the [3-2-1 rule](/en/blog/keep-photos-without-relying-only-on-the-cloud/).

## What RAID does, in one minute

RAID joins several disks so they act as one. In the common setups, one disk can break and the data is still readable, so the server keeps running while you replace it. That is about **availability**: less downtime when hardware fails.

## What RAID does not do

RAID mirrors whatever happens to your data. So if you delete a folder, the deletion happens on every disk. If a virus encrypts your files, it encrypts all of them. If the box is stolen or burns, every disk goes with it. None of these is a disk failing, so RAID does not help.

| What goes wrong | RAID helps? | A separate copy helps? |
|---|---|---|
| One disk dies | Yes | Yes |
| You delete or overwrite a file | No | Yes |
| Virus or ransomware | No | Yes, if the copy is not always connected |
| Fire, flood, theft | No | Yes, if the copy is elsewhere |
| The server itself fails | No | Yes |

## Where DogNAS stands

DogNAS turns an Android into a file server on your home Wi-Fi. It uses **one storage location** (the phone's memory, an SD card or a USB drive) and does **not combine disks** or mirror them. That is a limit, and we say so. It also means the question is not "which RAID?" but "where is my second copy?".

## A simple second copy, no RAID

1. **Keep your important files on two different drives.** For example, the DogNAS server and an external drive that stays unplugged most of the time.
2. **Copy from the server to the second drive** now and then, with an SFTP app on a computer. [How to connect](/en/blog/access-dognas-with-filezilla-winscp-cyberduck-rclone/).
3. **Keep one copy outside the house**, such as a drive at a relative's home, or a cloud copy of only the files you cannot replace.
4. **Test a restore once.** Open a file from the second copy to be sure it works.

If you want to reuse a laptop disk as the server's storage, read [reusing an old laptop hard drive](/en/blog/reuse-old-laptop-hard-drive-as-storage/). For the larger picture, see [traditional NAS or Android server](/en/blog/traditional-nas-vs-android-server/).

> [!warning]
> A server at home, with or without RAID, is not your only copy. Phones, disks and Wi-Fi all fail. Keep a second copy of anything you cannot replace.

## Frequently asked questions

?? Is RAID 1 (a mirror) a backup?
No. It is two disks holding the same data, so a deleted file disappears from both. It protects against one disk failing, not against mistakes.

?? Then why do people buy NAS boxes with RAID?
For uptime and capacity. If a disk breaks, the family can keep using the server. It is a good feature, as long as you do not treat it as the backup.

?? Does DogNAS need RAID?
No. DogNAS stores files on one disk and does not manage RAID. What matters is having a second copy somewhere else.

?? How often should I copy to the second drive?
As often as you can accept losing what changed since the last copy. For family photos, once a week or after a trip is a reasonable habit.

## Next step

Read [photos without relying only on the cloud: the 3-2-1 rule at home](/en/blog/keep-photos-without-relying-only-on-the-cloud/), then [what a NAS is and what it is for](/en/blog/what-is-a-nas-and-what-is-it-for-at-home/).
