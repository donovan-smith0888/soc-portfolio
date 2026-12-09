#!/usr/bin/env python3
"""
RECONSTRUCTED FROM COURSEWORK — not a separate repo project.
------------------------------------------------------------------
This script is assembled ONLY from the code described in Donovan
Smith's Google Cybersecurity Professional Certificate worksheets:

- "Update a file through a Python algorithm" (full, 5-page version)
- "Portfolio Activity: Updating file through Python Algorithm"
  (shorter version of the same algorithm)

The worksheet describes the algorithm in prose with short code
snippets; this file assembles those snippets into one runnable
script without adding logic the worksheet does not describe.

Scenario (from the worksheet): access to restricted content is
controlled by an allow list of IP addresses in "allow_list.txt".
A separate remove list identifies IP addresses that should no
longer have access. This algorithm automates updating the file.

NOTE: the worksheet refers to a remove_list but does not list its
contents. It is defined below as an empty list — replace it with
your own list. No sample IPs have been invented here. You also
need an "allow_list.txt" file (one IP address per line) in the
same folder before running this script.
"""

# The file that contains the allow list (from the worksheet).
import_file = "allow_list.txt"

# [FILL IN: the worksheet refers to a remove_list of IP addresses
# that should no longer have access, but does not list its
# contents. Replace [] with your list, e.g.:
# remove_list = ["203.0.113.7", "198.51.100.23"]  (example only)]
remove_list = []

# Open the file that contains the allow list.
# The with statement is used with .open() in read mode ("r");
# with manages resources by closing the file afterwards.
with open(import_file, "r") as file:
    # Read the file contents: .read() converts the file to a string.
    ip_addresses = file.read()

# Convert the string into a list: .split() splits by whitespace,
# so individual IP addresses can be removed.
ip_addresses = ip_addresses.split()

# Iterate through the remove list.
for element in remove_list:
    # Only remove elements that are actually in the list — applying
    # .remove() to an element that is not found would result in an
    # error. There are no duplicate IPs in the list, so .remove()
    # is safe to use here.
    if element in ip_addresses:
        ip_addresses.remove(element)

# Update the file with the revised list of IP addresses.
# "\n".join() converts the list back into a string, placing each
# element on a new line.
ip_addresses = "\n".join(ip_addresses)

# Open the file again, this time to write over its contents ("w"),
# and write the updated allow list back to it.
with open(import_file, "w") as file:
    file.write(ip_addresses)
