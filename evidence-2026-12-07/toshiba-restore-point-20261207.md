# Toshiba 1TB — Windows Restore Point Summary

**Prepared:** 2026-12-07 (read-only inspection on ddr5; nothing written to the drive)
**Drive:** TOSHIBA MQ01ABD100, serial 44P6P6H5T, /dev/sde1, NTFS label `JarvisNode_1`
**Mount:** /mnt/toshiba-ro, read-only (fuseblk ro). Left mounted read-only.
**Drive total size:** 1 TB (931 GiB). Used: ~440 GB across the folders below.

> Note: the backup folder is labeled **Jnode1** in the backup itself, even though Adam associates this drive with jnode6. The label is reported exactly as it appears on the drive; nothing was renamed.

## 1. The restore point

**Path:** `/WindowsImageBackup/Jnode1/Backup 2025-07-28 230215`
**Made:** 2025-07-28 23:02:15 (11:02 PM)
**Type:** Windows Backup — full backup (`backupType="full"`, `bootableSystemStateBackup="yes"`)
**Machine backed up:** **JNODE1** — AMD64, UEFI firmware, Windows 10 (version 10.0, build 26100), boot directory `C:\WINDOWS`
**Total size:** 395 GB

### What was backed up (BackupSpecs.xml)
- The entire **C: drive**, recursive file backup (`C:\*`)
- The EFI/system volume (HarddiskVolume1)
- System State and All-Critical flags are recorded as **not present** in BackupSpecs.xml — this is a full file backup of C: plus the EFI volume, not a separate system-state-only backup.

### Files in the backup folder
| File | Size | Notes |
|---|---|---|
| `5cd59ad1-f559-43ad-ba63-703e737fe33d.vhdx` | 394 GiB on disk (423,269,236,736 bytes) | Main C: image. Virtual size 931 GiB (999,475,592,192 bytes). Dynamic VHDX, created by Microsoft Windows 10.0.26100.0. Contains a GPT with a 16 MB Microsoft reserved partition and a 930.7 GB NTFS partition (the C: drive). |
| `Esp.vhdx` | 62 MiB on disk (65,011,712 bytes) | EFI system partition image. Virtual size 244 MiB. Contains a GPT with a 16 MB reserved partition and a 96 MB FAT partition (the EFI boot partition). |
| `BackupSpecs.xml` | 1,010 bytes | Backup specification (volumes, file specs) — see above. |
| `0e024d6d-..._Components.xml` | 17,642 bytes | VSS writer/components metadata; snapshot set id `7bf57156-d67f-43c6-a28d-155c12691738`. |
| `0e024d6d-..._Writer*.xml` (6 files) | 1.5–6.6 KB each | Per-writer VSS metadata. |
| `0e024d6d-..._AdditionalFiles*.xml` | 776 bytes | Additional files list. |
| `0e024d6d-..._RegistryExcludes.xml` | 6,884 bytes | Registry exclusions. |
| `0e024d6d-..._Writere8132975-...xml` | 7,052,806 bytes (~6.7 MB) | Writer metadata (large file list). |
| `.~lock.Esp.vhdx#` | 76 bytes, dated 2026-06-05 17:46 | LibreOffice lock file. Records that `Esp.vhdx` was opened in LibreOffice on machine `adam-MS-7640` on 2026-06-05 17:46. It is a lock artifact only; it is not part of the backup. |

### Catalog, logs, MediaId
- `Catalog/BackupGlobalCatalog` — 5,686 bytes, binary.
- `Catalog/GlobalCatalog` — 8,816 bytes, binary.
- `Logs/Backup_Error-28-07-2025_23-02-15.log` — **4 bytes, UTF-32 BOM only — effectively empty. No errors were recorded in the log.** (The filename follows Windows Backup's default `Backup_Error-<date>.log` naming; the file itself contains no error text.)
- `MediaId` — binary, present.
- `SPPMetadataCache/{0e024d6d-e505-4403-b889-ca39dd536be7}` — present.

## 2. Inside the main image (C: drive, inspected read-only via qemu-nbd -r)

The C: image was attached read-only and its NTFS partition listed (not extracted). It is a working Windows 10 desktop install, last written 2025-07-28 (hiberfil.sys and pagefile.sys both dated the backup day).

**Top level of C:**
- `Windows` (16 GB dir entry), `Program Files`, `Program Files (x86)`, `ProgramData` (14 GB), `Users`, `Python313` (438 MB), `CocosDashboard` (211 MB), `Recovery`, `System Volume Information`
- `hiberfil.sys` 13.7 GB, `pagefile.sys` 2 GB, `swapfile.sys` 16 MB, `DumpStack.log` / `DumpStack.log.tmp`
- Small root folders: `Ardian` (empty), `core` (4.5 KB), `modules` (1.5 KB), `MATS` (468 KB), `WCH.CN`, `Microsoft Shared`, `found.000`, `$WINDOWS.~BT`, `$Windows.~WS`, `Config.Msi`

**User profile:** `C:\Users\a` — the only real user account. Contents relevant to Adam's work:
| Folder / file | Size | Newest / notes |
|---|---|---|
| `Desktop` | 73 GB | `Ardian` folder; `AIHarmonic Codex Summary – The Unifie.py - Shortcut.lnk` (2025-07-17); assorted .py files, incl. `acdc34a4a30df11d33a9d051f7f868e90e95a4d6d7e4fae22c1.py` (2025-07-25) |
| `Documents` | 51 GB | `Android Gamesd`, `bone animator project`, `cape scene trsailer.mp4` (89 MB, 2025-03-13), DALL·E cape image (2025-03-12) |
| `Downloads` | 17 GB | `Adam_Hatchet_Legal_Dossier_Final` folder + .zip (2025-07-08), `Adam_Hatchet_Global_Timeline.png` (2025-07-08), `.ots` timestamp files |
| `ollama` | 11 GB | `llama.cpp` source tree + `.ollama` data |
| `source` | 1.7 GB | `Cortex_J_Bridge`, `repos` |
| `Cortex_J_Bridge` | 630 MB | C++ bridge: `Cortex_J_Bridge1.2.cpp`, `JarvisLlamaCore.cpp/.h`, `JarvisMemoryCore.cpp/.h`, `JarvisOllamaBridge.cpp/.h` |
| `JarvisProjects` | 4.4 MB | `llama-cpp-python` |
| `AI_Project` | 25 KB | Skeleton only: empty `api`, `config`, `models`, `modules` dirs + `.idea` |
| `core` | 8 KB | `engine.py`, `open_door.py` (2025-07-06) |
| `modules` | 14 KB | `guardian`, `neurodoc`, `pulse_engine`, `tensorflow_core` (empty dirs), `jarvis_bridge.py` |
| `memory` | 512 bytes | `memory_ops.py` |
| `logs` | 512 bytes | `log_writer.py` |
| `PycharmProjects` | 0 | Empty `PythonProject` |
| `GodotProjects` | 57 KB | `AngryBearPortalChos`, `AngryBearPortalChos1`, `casinno_demention`, `solorsystemncompany` |
| `MiniConda3`, `tensorflow310-env`, `PyCharmMiscProject`, `meshcentral_server`, `ansel`, `blobs`, `configs` | — | Present in profile, not individually sized |
| `jarvis_bridge.py` | 348 bytes | 2025-06-08 |
| `launch_ardian.ps1` | 141 bytes | 2025-06-06 |
| `JarvisLauncherLogs.txt` | 528 bytes | 2025-07-11 |
| `current block chain integrated.py` | 4,399 bytes | 2025-07-06 (+ `.txt` copy) |
| `scan_harmonic_lattice.py` | 2,508 bytes | 2025-07-10 |
| `analyze_and_fix.py` | 3,052 bytes | 2025-07-18 |

**Installed-app traces (ProgramData / AppData):** ASUS, Autodesk, Blender Foundation, Claude, Creality / Creality Slicer, Cycling '74, FL Cloud Plugins, FreeCAD, GIMP, Godot, Image-Line (FL Studio), JetBrains, LM Studio, LibreOffice, balenaEtcher, Chocolatey, Incredibuild, Microsoft Visual Studio / OneDrive, Mozilla. This matches a dev + music + 3D workstation.

## 3. Other top-level folders on the Toshiba drive (read-only skim)

| Folder | Size | Files | Newest file | What it is |
|---|---|---|---|---|
| `WindowsImageBackup` | 395 GB | — | 2025-07-28 | The restore point above |
| `DevTools` | 25 GB | 83,419 | 2025-07-18 13:56 | Toolchains/source trees: curl source, CMake, Visual Studio files |
| `ollama` | 11 GB | 1,412 | 2025-07-10 14:08 | Ollama data + llama.cpp (mirrors the image's `Users\a\ollama`) |
| `JarvisX_Core_Main` | 6.2 GB | 1,235 | 2025-07-04 10:33 | C++ Jarvis core: `JarvisX_Core_Main.cpp`, `CommandRouter`/`CammandRouter.cpp`, `MemoryCore.cpp`, `lib`, `logs`, VS solution |
| `source` | 1.2 GB | 450 | 2025-06-11 00:10 | Source copies (incl. `libcurl.lha`) |
| `EnvBackup` | 1.2 GB | 16,693 | 2025-07-06 15:46 | Python virtualenv backup (`testenv`) |
| `System Volume Information` | 820 MB | — | — | NTFS system metadata |
| `Cortex_J_Bridge` | 532 MB | 49 | 2025-07-03 06:38 | C++ bridge project (same as in the image): llama/ollama/memory cores, CMake + VS solution |
| `SystemLinkVault` | 150 MB | 11,834 | 2025-07-14 11:40 | Vault data incl. `integration_map.json` |
| `AI_Project` | 12 MB | 794 | 2025-07-10 14:16 | Python AI project: `main.py`, `api`, `config`, `models`, `modules`, `tests`, `requirements.txt` |
| `D.S.A.P` | 1.4 MB | 101 | 2025-07-25 21:23 | Small project, main file `D.S.P.A.py` |
| `JarvisProjects` | 4.1 MB | 128 | 2025-06-08 22:10 | Jarvis project files |
| `code-context` | 0 | 0 | — | Empty folder |
| `.bito` | — | 11 | 2025-06-09 20:57 | Bito (AI code assistant) VS Code data |

**Loose files at drive root:** `Git-2.49.0-64-bit.exe` (67 MB), `VSCodeUserSetup-x64-1.100.3.exe` (103 MB), `VisualStudioSetup (1).exe` (4.3 MB), `curl-8.14.1.zip` (6.5 MB), `libcurl.lha` (2.6 MB), `Ollama.lnk`, `# Triadic Force.py` (2,162 bytes, 2025-06-07) with `# Triadic Force.py.ots` and `# Triadic Force.py.ots.zip` (2025-09-09), `jarvis_patch_agent.py` (704 bytes, 2025-06-07 — reads `fix_instructions.txt`), `hash` (76-byte note: "The hash is in the .sha256.json alongside the filename"), `Untitled Document` (1 byte), `$RECYCLE.BIN` (14 KB).

## 4. Notable facts
- **No errors in the backup log.** The `Backup_Error-...log` file is empty (BOM only).
- The backup is a **full** Windows Backup of machine **JNODE1** (not jnode6), made **2025-07-28 23:02:15**, and it completed with its VHDX files intact (main image 394 GiB, EFI image 62 MiB).
- The C: image holds Adam's July-2025 working state: Jarvis/Cortex bridge C++ code, Ollama + llama.cpp, Python AI project skeleton, the triadic/harmonic scripts (`scan_harmonic_lattice.py`, `current block chain integrated.py`), a legal dossier + global timeline (2025-07-08), and large Desktop/Documents media (73 GB + 51 GB).
- A LibreOffice lock file shows `Esp.vhdx` was opened on machine `adam-MS-7640` on **2026-06-05 17:46** — after the backup date, before today.
- The drive also carries live (non-image) copies of the same projects at its root (`JarvisX_Core_Main`, `Cortex_J_Bridge`, `AI_Project`, `ollama`, `source`), newest files early-to-mid July 2025.
- ddr5's `/tmp` was full during inspection, which broke one `sort` temp file while dating `DevTools`; the DevTools newest date was obtained without sort instead. No data was written to the Toshiba drive at any point; the drive remains mounted read-only at `/mnt/toshiba-ro`.
