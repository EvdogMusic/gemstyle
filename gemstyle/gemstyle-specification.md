Version 0.2.3

This document is released under a [Creative Commons Attribution 4.0 International Licence](https://creativecommons.org/licenses/by/4.0/deed.en).

# Abstract

This document specifies the Gemini stylehint file format, aka **"Gemstyle"** (`.gmi.style`). Gemstyle is not a protocol extension of Gemini: it is an original file format modeled on the Gemini hypertext format `.gmi` aka **"gemtext"**.

Gemstyle is not a companion file to gemtext in the way that `.css` is a companion to an `.html` file; rather, it is better understood as a preprocessor file such as `.sass` that minifies into an internal footer `<style>` block, known as a Gemtext **Style Line**. [The specification file for the Gemtext Style Line can be found here](/gemtext-style-line-specification.md).

Gemstyle may be used for any other purpose for which it is suitable. The Gemstyle file format uses the as-yet unregistered MIME type text/gemstyle.

# Conventions used in this document

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in [BCP14].

Gemstyle is specified here in its so-called "canonical form". Since text/gemstyle is a subtype of MIME type "text", line breaks are therefore represented by the sequence CRLF; text/plain is also permitted.

# Line oriented design

Each line in a `.gmi.style` file is one of two types:

- Style lines
- Comment lines

To be compliant with this specification, software which parses Gemstyle documents MUST handle Style lines and Comment lines as described below.

## Style lines

The Gemstyle Style line consists of, in order:

1. The tilde character `~`
2. An optional Gemtext tag (one of: `#`, `##`, `###`, `*`, `>`, `=>`)
3. A key from the fixed vocabulary, including its terminal `:`
4. A value from the key's fixed vocabulary

Any amount of whitespace may appear between these four components or after the fourth component; parsers MUST ignore all whitespace. Best practice is to write a single space between each component, [as shown here](/gemstyle/examples/gemstyle-example.gmi.style). No functions, commas, semicolons, or curly brackets are permitted.

Any Style line that begins with `~` but does not follow the above sequence is considered an invalid Style line and MUST be ignored by the parser.

In cases where a `.gmi.style` file contains multiple lines with the same tag-key combination (including untagged), the last-read value takes precedence.

## Comment lines

Any line that does not begin with `~` (including empty lines) is a Comment line and MUST be ignored by the parser.

# Formal grammar

```
	gemstyle-document = *(gemstyle-line CRLF) [gemstyle-line]
	gemstyle-line    = style-line / comment-line

	style-line       = "~" *WSP [tag *WSP] key ":" *WSP value *WSP
	tag    			 = "###" / "##" / "#" / "=>" / ">" / "*"
	key              = 1*(ALPHA / DIGIT / "-")
	value            = 1*(ALPHA / DIGIT / "#" / "." / "-")

	comment-line     = [ non-tilde *(WSP / VCHAR) ]
	non-tilde        = WSP / %x21-7D / UTF8-2v / UTF8-3 / UTF8-4

	VCHAR            =/ UTF8-2v / UTF8-3 / UTF8-4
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

## Version

```
	~ gemstyle: 0.2
```

- Patch version numbers are truncated.
- Does not accept tags; applies to entire page.
- A future-proofing key.

## Standard keys

### Background colors (light and dark)

```
	~ light-back-color: #DDD
	~ dark-back-color: #110
```

- Value: any 3- or 4-digit hex code.
- Does not accept tags; applies to entire page.

### Font colors (light and dark)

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

- Values: none, last-heading, all-headings
- last-heading: pins the most recent heading of any level to the top of the viewport.
- all-headings: pins all three heading levels.
- Does not accept tags; applies to entire page.

### Collapsible headings

```
	~ collapsible: passive
```

- Values: none, passive, active
- Allows content inside headings to be collapsible; loads uncollapsed (passive) or collapsed (active).
- Accepts only #, ##, ###, and untagged. Only affects headers.

# Tagged and untagged specificity

Gemtext tags can be combined with 10 of the keys to form tagged keys, increasing the total number of unique keys from 19 to 76 (9 × 7 + 1 × 4 + 9).

Untagged keys apply to all elements unless overridden by a tagged key for that specific element. For example:

```
	~ # align: center
	~ align: right
	~ ### align: left
```

- Centre alignment is applied to Heading 1.
- Left alignment is applied to Heading 3.
- Right alignment is applied to Heading 2, Quote, Link, List, and Paragraph text.

The preformatted text tag is the exception: it always remains unstyled (always left-right direction, always left-aligned, always monospace).

# Example

Below is a poor practice, but valid, example of a `.gmi.style` file:

```
	~ family:serif
	~light-back-color:#FB0
	~ saturation: 0.92
	~font-spacing: 1.1
	~     line-spacing:     1.5
	~=> slant:italic
```

_(Whitespace is ignored by the parser.)_

The client decides if, and how, to implement each key. For example:

- A terminal MAY read only \*-color: keys, converting them to ANSI escape codes.
- A phone client MAY accept most keys but ignore direction, and choose to implement back-color and saturation together as a background gradient.
- A desktop GUI client MAY implement all keys except for where user-set overrides exist.

## Minification for Gemtext Style line

A `.gmi.style` document is minified into a Gemtext Style line using the following steps:

1. Split the document into individual lines.
2. Keep only lines beginning with `~`. If no lines remaining, return an error.
3. From each remaining line, strip the leading tilde (`~`) and all whitespace.
4. Join the resulting strings with `;` and prepend a single `~` (e.g., `"~" + line_1 + ";" + ... + line_n-1 ";" + line_n`).

This returns the following string, for use with a Gemtext Style line:

```
	~family:serif;light-back-color:#FB0;saturation:0.92;font-spacing:1.1;line-spacing:1.5;=>slant:italic
```

# Client requirements and recommendations

Clients MAY choose to reject any given tag, key, or value that it does not intend to implement. Any Style line that the client chooses to reject MUST be treated as an invalid Style line and ignored during parsing.

Clients that implement any colour related key (`*-color:` or `saturation:`) SHOULD follow [WCAG colour guidelines](https://www.w3.org/TR/WCAG21/#distinguishable) to determine what contrast ratios and alpha transparency levels are harmful to user accessibility, and MUST automatically ignore any such harmful stylehints before they reach the user.

# MIME type

Servers SHOULD serve `.gmi.style` files as text/gemstyle, but MAY serve them as text/plain.

# Versioning

- **Tag vocabulary** is mapped to Gemtext tags and will only ever update to adopt new tags added to the official Gemtext specification.
- **Key vocabulary** is closed throughout Version 0.x.x. Adding new keys requires a major version bump (starting at 1.0.0), widespread demand, and explicit willingness from major clients to adopt.
- **Closed value sets:** Permitted values for version:, direction:, align:, and the valid ranges/scopes of float- and hex-valued keys are closed and MUST NOT change within the same major version.
- **Extensible value sets (Minor versions):** Additional values for family:, weight:, slant:, scroll-behavior:, scroll-snap:, load-effect:, sticky:, and collapsible: MAY be introduced in a minor version when justified by sufficient user need; clients MAY opt into minor version adoption at their leisure, and SHOULD gracefully ignore unrecognised values from newer minor versions.
- **Non-spec changes (Patch versions):** Meaningful changes that do not alter the file format specification itself (such as substantive documentation clarifications or reference parser bug fixes) are released as patch versions (0.0.x). Clients SHOULD adopt patch versions at their earliest convenience.

# Links

- [The Gemstyle guide](/README.md)
- [The Gemstyle FAQ page](/gemstyle/gemstyle-faq.md)
- [The Gemtext Style line specification](/gemtext-style-line/gemtext-style-line-specification.md)
- [A Gemstyle file example](/gemstyle/examples/gemstyle-example.gmi.style)
- [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
- [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)

© 2026 Evdog. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en).
