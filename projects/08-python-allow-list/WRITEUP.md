# Project 8 — Python Allow-List Automation

**Worksheets covered:**
- #15 — Portfolio Activity: Updating file through Python Algorithm (`Portfolio_Activity_Updating_file_through_Python_Algorithm.pages`, 3 pages — shorter version)
- #21 — Update a file through a Python algorithm (`Update_a_file_through_a_Python_algorithm.pages`, 5 pages — full version)

**Source:** Google Cybersecurity Professional Certificate coursework. The script in `allow_list.py` is reconstructed ONLY from the code described in these two worksheets. The shorter version (#15) and the full version (#21) describe the same algorithm; #21 gives the complete code.

## Title / Tools / Scenario / What I did / What I found / What I'd do in a real SOC

**Tools:** Python — `open()`, `with`, `.read()`, `.split()`, `for`, `.remove()`, `"\n".join()`, `.write()`
**Scenario:** At a healthcare company, access to restricted content is controlled with an allow list of IP addresses. The `allow_list.txt` file identifies these IP addresses. A separate remove list identifies IP addresses that should no longer have access to this content. I created an algorithm to automate updating the `allow_list.txt` file and remove the IP addresses that should no longer have access. (Shorter version #15 frames it the same way: a security analyst at a health care company, regularly updating a file of employees authorized to work with patients' personal records, with restriction based on IP address.)
**What I did:** Built the algorithm step by step, as described in the full worksheet (#21):
1. **Open the file that contains the allow list** — assign the file name as a string to `import_file` (`"allow_list.txt"`), then open it for reading with a `with` statement: `with open(import_file, "r") as file:`. The `with` keyword manages resources by closing the file after exiting the statement; `"r"` indicates read mode.
2. **Read the file contents** — `.read()` converts the file into a string, assigned to `ip_addresses`.
3. **Convert the string into a list** — `.split()` splits the string by whitespace into a list of IP addresses, reassigned to `ip_addresses`, so individual addresses can be removed.
4. **Iterate through the remove list** — a `for` loop with loop variable `element` iterates through `remove_list`.
5. **Remove IP addresses that are on the remove list** — inside the loop, a conditional checks whether the loop variable `element` is found in `ip_addresses` (checking first matters, because applying `.remove()` to an element that is not in the list would result in an error), then applies `ip_addresses.remove(element)`. This works because there are no duplicate IPs in the list — every device on the network has its own IP address.
6. **Update the file with the revised list** — `"\n".join(ip_addresses)` converts the list back into a string with each element on a new line, then a second `with` statement opens the file for writing (`"w"`, which writes over the existing contents) and `.write(ip_addresses)` saves the revised list.
**What I found:** The algorithm removes every IP address in the remove list from `allow_list.txt` and rewrites the file with only the authorized addresses — so restricted content is no longer accessible to the removed IPs. As the worksheet summary puts it, the work used "multiple Python disciplines in order to parse information in a file and also use an algorithm in order to keep important security documentation up to date."
**What I'd do in a real SOC:** Before running this against a production allow list, add logging of which IPs were removed and when, and a dry-run mode that shows what would change without writing the file.

📎 Code: `allow_list.py` — reconstructed from the worksheet's own code snippets.

## Notes on the reconstruction

- The worksheet describes the code in prose with short snippets; `allow_list.py` assembles those snippets into a single runnable script without adding logic the worksheet does not describe.
- The worksheet refers to a `remove_list` but does not list its contents. In `allow_list.py` it is defined as an empty list with a `[fill in]` comment — no sample IPs were invented. To run the script, supply your own `allow_list.txt` and `remove_list`.
- One sentence in the worksheet's explanation of the `for` loop says it iterates "through the sequence ip_addresses"; the worksheet's own code iterates `remove_list`, and the script follows the code.
