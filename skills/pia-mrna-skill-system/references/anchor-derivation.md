# Derive the short anchor

Read bytes without newline conversion. Replace only the sole YAML line beginning with the Greek lowercase pi and ending in the 16-digit anchor with the UTF-8 bytes of `π-anchor: PENDING` in memory. Keep its newline. Hash that temporary core with SHA3-512. Hash each guide from its bytes with SHA3-512 in ascending relative POSIX path order.

Join the lowercase hexadecimal digests, core first, with ASCII colons. SHA3-512 the joined ASCII bytes and take the first 16 hex digits. Replace the field in memory and repeat the derivation as a check. Never substitute the SHA-256 lock digests. The short identifier excludes assets and is neither a signature nor a ledger proof.
