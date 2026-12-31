Version 0.2.3

This document is released under a [Creative Commons Attribution 4.0 International Licence](https://creativecommons.org/licenses/by/4.0/deed.en).

# Abstract

This document specifies the **Style Line**, a community extension to the Gemini hypertext format, aka **"gemtext"** (`.gmi`). The Gemtext Style line is not a protocol extension, nor is it a part of the official `.gmi` file format specification. It is a community file format extension that is opt-in at the client and author level.

The Gemtext Style line facilitates the expression of styling suggestions that clients may choose to honour in whole, in part, or not at all. Clients may read the Style line to utilise the full set of styling suggestions, to utilise a subset, or simply [to hide it from the user](/gemtext-style-line/strip_style_line.py). All are compliant: rendering remains under the exclusive control of the client. Clients that do not read the Style line will instead read it as a Text line.

The Gemtext Style line is designed for the purposes of facilitating **Gemstyle** vocabulary, but may be used for any other purpose for which it is suitable. [The specification file for the Gemstyle file format can be found here](/gemstyle/gemstyle-specification.md).

# Conventions used in this document

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in [BCP14].

The Gemtext Style line is specified here in its so-called "canonical form".

# The Style line

Clients implementing the reading of the Gemtext Style line MUST include the following to their implementation of Gemtext's augmented BNF specification, before `text-line`:

```
gemtext-line     =/ style-line
style-line       = "~" *VCHAR
```

`CRLF` is absent, meaning that any line beginning with a tilde (`~`) that is not the final line is not a `style-line`. No whitespace is permitted. Style lines are only recognised in normal mode: a line that begins with "```~" MUST NOT be read as a Style line.

## Example

Below is an example of a Gemini Style Line, using Gemstyle vocabulary:

```
~family:serif;light-back-color:#FB0;saturation:0.92;font-spacing:1.1;line-spacing:1.5;=>slant:italic
```

# Client requirements and recommendations

Clients adopting Gemtext Style lines MUST provide users the option to disable its styling effects. This disabling feature SHOULD be available per-page, per-site, and globally. Clients SHOULD hide visibility of the Style line to the user by default.

GUI clients that already implement per-domain theming (e.g. Lagrange, Geopard, GemiNaut) are RECOMMENDED to apply properties specified by the Gemtext Style line and algorithmically generate all others.

Clients adopting Style lines for the purposes of reading Gemstyle vocabulary are RECOMMENDED to use a parser for their client that is output-equivalent to the [Gemstyle reference parser](/gemstyle/gemstyle_parser.py). The tags, keys, and values of Gemstyle are outlined in the [Vocabulary section of the Gemstyle specification](/gemstyle/gemstyle-specification.md).

# Links

- [The Gemstyle guide](/README.md)
- [The Gemstyle FAQ page](/gemstyle/gemstyle-faq.md)
- [The Gemstyle specification](/gemstyle/gemstyle-specification.md)
- [A Gemstyle file example](/gemstyle/examples/gemstyle-example.gmi.style)
- [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
- [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)

© 2026 Evdog. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en).
