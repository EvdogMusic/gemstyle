Version 0.1.0

# Abstract

This document specifies the Gemini stylehint format, aka **"Gemstyle"** (`.gmi.style`). Gemstyle is intended to serve as an optional companion to text/gemini documents, aka **gemtext** (`.gmi`), in the same way that a `.css` file is a companion to an `.html` file, although it can be used for any other purpose for which it is suitable. Gemstyle is served via Gemini using the as-yet unregistered MIME type text/gemstyle.

Gemstyle is a community proposal, not a protocol extension, and is not part of the gemtext specification. It does not modify the .gmi file format. A `.gmi.style` file expresses styling suggestions that clients may honour in whole, in part, or not at all. A text-based client that ignores a `.gmi.style` file remains fully compliant, as does a client that accepts only a subset of its keys. Rendering remains under the exclusive control of the client.

# Conventions used in this document

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in [BCP14].

Gemstyle is specified here in its so-called "canonical form" and, since text/gemstyle is a subtype of MIME type "text", line breaks are therefore represented by the sequence CRLF. Note however that the Gemini network protocol specification allows any subtype of "text" to be transmitted with line breaks represented by LF alone.

# Line oriented design

Each line in a `.gmi.style` file is one of two types:

- Style lines
- Comment lines

To be compliant with this specification, software which parses Gemstyle documents MUST handle style lines and comment lines as described below.

## Style lines

A style line begins with the tilde character `~`. The remainder of the line consists of, in order:

1. An optional Gemtext tag (one of: `#`, `##`, `###`, `*`, `>`, `=>`)
2. A key from the fixed vocabulary, terminated by `:`
3. A value from the key's fixed vocabulary

Any amount of whitespace may appear between these components; the parser MUST ignore all whitespace. Best practice is a single space between each component. No functions, commas, semicolons, or curly brackets are permitted.

Any style line that begins with `~` but does not follow the above sequence is considered an invalid style line and MUST be ignored by the parser.

In cases where there exist multiple lines with the same tag-key combination (including untagged) in a `.gmi.style` file, the last-read value takes precedence.

## Comment lines

Any line that does not begin with `~` (including blank lines) is a comment line and MUST be ignored by the parser.

# Formal grammar

```
        gemstyle-document = *(gemstyle-line CRLF) [gemstyle-line]
        gemstyle-line    = style-line / comment-line

        style-line       = "~" *WSP [gemtext-tag *WSP] key ":" *WSP value *WSP
        gemtext-tag      = "###" / "##" / "#" / "=>" / ">" / "*"
        key              = 1*(ALPHA / DIGIT / "-")
        value            = 1*(ALPHA / DIGIT / "#" / "." / "-")

        comment-line     = [ non-tilde *(WSP / VCHAR) ]
        non-tilde        = WSP / %x21-7D / UTF8-2v / UTF8-3 / UTF8-4

        VCHAR           =/ UTF8-2v / UTF8-3 / UTF8-4
        UTF8-2v          = %xC2 %xA0-BF UTF8-tail ; no C1 control set
                         / %xC3-DF UTF8-tail

        ; ALPHA         from [STD68]
        ; DIGIT         from [STD68]
        ; CRLF          from [STD68]
        ; WSP           from [STD68]
        ; VCHAR         from [STD68]
        ; UTF8-3        from [STD63]
        ; UTF8-4        from [STD63]
        ; UTF8-tail     from [STD63]
```

# Vocabulary

The set of recognised keys is closed and contains 19 entries: 12 standard, 6 experimental (GUI-only), and 1 for version.

If a client does not understand or does not accept a given line, it MUST skip it.

## Standard keys

### Background colors

```
	~ light-back-color: #DDD
	~ dark-back-color: #110
```

- Value: any 3- or 4-digit hex code.
- Does not accept tags; applies to entire page.

### Font colors

```
	~ light-font-color: #124
	~ dark-font-color: #EB9
```

- Value: any 3- or 4-digit hex code.

### Font family

```
	~ family: serif
```

- Values: serif, sans-serif, monospace, cursive, fantasy, system,
  cjk-serif

### Font weight

```
	~ weight: bold
```

- Values: normal, bold

### Font slant

```
	~ slant: italic
```

- Values: normal, italic

### Font size, font spacing, and line spacing

```
	~ size: 1.5
	~ font-spacing: 1
	~ line-spacing: 0.67
```

- Value: any 2dp float between 0.5 and 2.0.
- 1.00 is the client's default. Integers and 1dp floats are treated as 2dp floats; floats with ≥3 decimal places are rounded to 2dp.

### Text align

```
	~ align: right
```

- Values: left, center, right, justified

### Text direction

```
	~ direction: left-right
```

- Values: left-right, right-left, top-bottom, bottom-top
- Does not accept tags; applies to entire page.
- top-bottom and bottom-top denote vertical writing systems (e.g. Tategaki, Tagbanwa).

## Experimental keys (GUI-only)

### Page saturation

```
	~ saturation: 1.2
```

- Value: any 2dp float between 0.5 and 2.0.
- 1.00 is the client's default. Integers and 1dp floats are treated as 2dp floats; floats with ≥3 decimal places are rounded to 2dp.
- Does not accept tags; applies to entire page.

### Scroll behaviour

```
	~ scroll-behavior: smooth
```

- Values: none, smooth
- Smooth (vs. instant) jump between page sections when navigating section links.
- Does not accept tags; applies to entire page.

### Scroll snap

```
	~ scroll-snap: proximity
```

- Values: none, proximity
- Snaps to #, ##, or ### headings if nearby.
- Does not accept tags; applies to entire page.

### Load effect

```
	~ load-effect: fade-in
```

- Values: none, fade-in, slide-up
- Visual effect upon loading the page.
- Does not accept tags; applies to entire page.

### Sticky headings

```
	~ sticky: last-heading
```

- Values: none, last-heading, all-headers
- last-heading: pins the most recent heading of any level to the top of the viewport.
- all-headings: pins all three heading levels.
- Does not accept tags; applies to entire page.

### Collapsible

```
	~ collapsible: passive
```

- Values: none, passive, active
- Allows content inside headings to be collapsible; loads uncollapsed (passive) or collapsed (active).
- Accepts only #, ##, ###, and untagged. Only affects headers.

## Version

```
	~ version: 0.1.0
```

- Does not accept tags; applies to entire page.
- A future-proofing key; currently unnecessary.

# Tagged and untagged specificity

Gemtext tags can be combined with 10 of the keys to form tagged keys, increasing the total number of unique keys from 19 to 76 (9 × 7 + 1 × 4 + 9).

Untagged keys apply to all elements unless overridden by a tagged key for that specific element. For example:

```
	~ # align: center
	~ align: right
	~ ### align: left
```

- Heading 1 text is centered.
- Heading 3 text is left-aligned.
- Heading 2, Quote, Link, List, and Paragraph text are right-aligned.

The preformatted text tag is the exception: it always remains unstyled (always left-right direction, always left-aligned, always monospace).

# Example

Below is a poor practice, but valid, example of a gemstyle file:

```
	~ family:serif
	~light-back-color:#FB0
	~ saturation: 0.92
	~font-spacing: 1.1
	~     line-spacing:     1.5
	~=> slant:italic
```

*(Whitespace is ignored by the parser.)*

The client decides how to implement each key. For example:

- A terminal may read only *-color: keys, converting them to ANSI escape codes.
- A phone client may accept most keys but ignore direction, and choose to implement back-color and saturation together as a background gradient.
- A desktop GUI client may implement all keys except user-set overrides.

# File location

A `.gmi.style` file is served from the same folder as the `.gmi` file it styles, using case-sensitive identical names, in one of two ways:

## Page-based

```
	my-capsule.gmi
	my-capsule.gmi.style
```

## Folder-based

```
	capsule-folder/
	├ index.gmi
	├ about.gmi
	├ capsule-folder.gmi.style
	└ gemlog/
	  ├ index.gmi
	  └ 2026-09-15-thoughts.gmi
```

If both a page and a folder `.gmi.style` exist, the page file takes precedence. For root-level folder-based Gemstyle files, use `root.gmi.style`.

There is no nesting: `capsule-folder.gmi.style` does not affect `.gmi` files inside `gemlog/`. Authors are recommended to place a copy in subdirectories as needed (e.g. `gemlog.gmi.style`).

# Client behaviour

For a file at `[folder]/[file].gmi`, the client:

1. Fetches `[file].gmi` (as normal).
2. If the response is `20`, it MAY issue a request for `[file].gmi.style`.
  - If the response is `20`, it renders `[file].gmi` using the styling of `[file].gmi.style`.
3. If the response is `4x` or `5x`, it MAY issue a request for `[folder].gmi.style` (or `root.gmi.style` if `[file].gmi` is in the root folder).
  - If the response is `20`, it renders `[file].gmi` using the styling of `[folder].gmi.style`.
4. If the response is `4x` or `5x`, the client renders `[file].gmi` without styling.

## Server-assisted discovery

A Gemstyle-aware server MAY include a style parameter in its initial `20` response META header to avoid extra round-trips:

- `20 text/gemini; charset=utf-8; style=[file-or-folder].gmi.style\r\n` instructs the client to fetch that specific file directly.
- `20 text/gemini; charset=utf-8; style=none\r\n` tells the client that no Gemstyle applies; the client MUST NOT send follow-up requests.

If the server does not send a style parameter and the client issues a speculative request for a .gmi.style file that does not exist:

- `51 No Gemstyle\r\n` indicates that neither [file].gmi.style nor [folder].gmi.style exist for [file].gmi.
- `51 Not Found\r\n`, or any other `51` response, indicates the requested file does not exist.

## GUI clients with algorithmic theming

GUI clients that already implement per-domain theming (e.g. Lagrange, Geopard, GemiNaut) are recommended to apply properties specified by the stylehint file and algorithmically generate all others.

## Mandatory client requirements

Clients adopting Gemstyle MUST provide users the option to disable it, globally and/or per-site.

Clients are recommended to abort or ignore a .gmi.style file that exceeds 8 KB.

# MIME type

Servers SHOULD serve .gmi.style files as text/gemstyle. Because many static servers and hosting platforms default unknown extensions to text/plain, clients MUST also accept `.gmi.style` files served as text/plain.

# Versioning

- **Tag vocabulary** is mapped to Gemtext tags and will only ever update to adopt new tags added to the official Gemtext specification.
- **Key vocabulary** is closed throughout Version 0.x.x. Adding new keys require a major version bump (starting at 1.0.0), widespread demand, and explicit willingness from major clients to adopt.
- **Closed value sets:** Permitted values for version:, direction:, align:, and the valid ranges/scopes of float- and hex-valued keys are closed and MUST NOT change within the same major version.
- **Extensible value sets (Minor versions):** Additional values for family:, weight:, slant:, scroll-behavior:, scroll-snap:, load-effect:, sticky:, and collapsible: MAY be introduced in a minor version when justified by sufficient user need; clients MAY opt into minor version adoption at their leisure, and SHOULD gracefully ignore unrecognised values from newer minor versions.
- **Non-spec changes (Patch versions):** Meaningful changes that do not alter the file format specification itself (such as substantive documentation clarifications or reference parser bug fixes) are released as patch versions (0.0.x). Clients SHOULD adopt patch versions at their earliest convenience.

# Links

- [The Gemstyle guide](gemstyle-guide)
- [The Gemstyle FAQ page](gemstyle-faq)
- [A Gemstyle file example](gemstyle-example)
- [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
- [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)
