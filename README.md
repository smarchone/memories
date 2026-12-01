# memories

**Turn 100 GB of iCloud photos into shareable videos and posters, without downloading the library.**

Your Mac already keeps a thumbnail, date and Apple's labels for every photo. That's enough to pick and preview a memory with zero downloads; only the final fetches the few originals it uses.

```
pick ──▶ edit ──▶ compose ──▶ preview (0 MB) ──▶ final
```

**Stack:** Claude Code skill · [osxphotos](https://github.com/RhetTbull/osxphotos) · Apple Vision · [Remotion](https://remotion.dev). Your library is read-only.

## Use

```bash
cd remotion && npm install && cd ..
python3 tools/build_index.py
claude
```

```
/memories "Rajasthan forts, no people"            → storyboard · reply "go" or "swap 08"
/memories preview rajasthan-forts poster          → poster from thumbnails
/memories preview rajasthan-forts video           → video from thumbnails
/memories final rajasthan-forts video             → full quality
```

More: [COMMANDS.md](COMMANDS.md) · [MENTAL_MODEL.md](MENTAL_MODEL.md)

## License

[Apache 2.0](LICENSE). See [NOTICE](NOTICE) for third-party parts (Remotion skills and Remotion itself are under their own terms).
