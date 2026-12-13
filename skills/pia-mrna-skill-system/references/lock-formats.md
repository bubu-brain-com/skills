# Maintain lock history

Use one JSON lock named after the directory. Set skill, activeVersion and immutableCore. In versions, keep historical rows and append an entry keyed by the new version. Record coreHash as sha256, coreSha3_512 as sha3-512 and piAnchor as 16 lowercase hex characters. Record transcripts and assets as maps from relative POSIX paths to sha256 digests. Use algorithm:hex strings. Exclude the lock itself. The history list records superseded versions. A missing active row or an extra file fails verification. Preserve historical bytes in Git.
