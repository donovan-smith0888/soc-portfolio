# Project 9 — Linux File Permissions

**Worksheets covered:**
- #5 — Current File Permissions (`Current_File_Permissions.pages`, 1 page)

**Source:** Google Cybersecurity Professional Certificate coursework. All paths and permissions below are from the worksheet itself.

## Title / Tools / Scenario / What I did / What I found / What I'd do in a real SOC

**Tools:** Linux file permissions — user / group / other, read / write / execute
**Scenario:** Document the file structure of the `/home/researcher2/projects` directory and the permissions of the files and subdirectory it contains.
**What I did:** Listed every file and the subdirectory with its permissions:

| File / directory | User | Group | Other |
|---|---|---|---|
| `project_k.txt` | read, write | read, write | read, write |
| `project_m.txt` | read, write | read | none |
| `project_r.txt` | read, write | read, write | read |
| `project_t.txt` | read, write | read, write | read |
| `.project_x.txt` | read, write | write | none |
| `drafts/` (subdirectory) | read, write, execute | execute | none |

**What I found:** Permissions are inconsistent across files in the same directory. `project_k.txt` is readable and writable by everyone, while `project_m.txt` gives other users nothing and `.project_x.txt` gives the group write access but no read access. The `drafts/` subdirectory is the most sensibly locked down: the owner has full access, the group can only execute (traverse into it), and other users have nothing.
**What I'd do in a real SOC:** Treat a permission listing like an access review — flag world-writable files such as `project_k.txt`, confirm who actually needs write access, and tighten to least privilege. A hidden file (`.project_x.txt`) with group-write permission is worth a second look, since hidden files are easy to overlook in a review.

## Notes

- This is a Linux permissions exercise from the coursework, not a review of a real system. The directory path and filenames are the worksheet's.
