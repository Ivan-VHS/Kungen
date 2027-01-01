# Kungen — Product Completion Profile (2027)


> **Portfolio baseline:** [Free Toolchain and Product Quality Standard — 2027](https://github.com/Ivan-VHS/Reaper/blob/docs/free-toolchain-standard-2027/docs/FREE_TOOLCHAIN_AND_PRODUCT_QUALITY_2027.md). The shared contract owns default free toolchains, release evidence and common security gates; this profile defines the product-specific implementation.
**Product boundary:** Martial-arts school handbook, curriculum and offline reader. The handbook's reviewed Markdown and source/provenance records are authoritative; the Tk reader is a local, read-only presentation tool.

## Primary toolchain
- Reader: Python 3.15.3 as the current validation lane while preserving the repository's declared minimum supported Python version.
- UI: built-in Tk/ttk; avoid bundling an unneeded browser/WebView runtime.
- Documentation: MkDocs Material with strict link/navigation build.
- Free QA: Ruff for Python hygiene, pytest for reader logic, Markdownlint and Vale for text consistency, lychee for links.
- Packaging: PyInstaller or another approved free packager only after clean-machine launch validation and license review.

## Release gates
1. Build the documentation site with strict mode and no unresolved navigation or local-link errors.
2. Test reader indexing, search, bookmark and recent-reading persistence on a clean profile.
3. Verify safe behavior for missing/renamed source documents, malformed configuration and read-only folders.
4. Validate that the reader opens the local authored corpus without a network dependency.
5. Review martial-arts history, lineage, safety and effectiveness claims for provenance and careful wording.
6. Run the reader on supported Windows/Linux Python versions and test the packaged offline application.
7. Validate accessibility basics: keyboard navigation, readable focus, scalable text and usable contrast.

## Acceptance evidence
Keep curriculum source, site output and reader build separate. Release evidence includes strict documentation build, Python test report, offline launch verification and a versioned package digest. Do not claim external recognition or lineage without evidence.
