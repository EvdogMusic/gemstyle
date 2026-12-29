# Gemtext Style line & Gemstyle FAQ

## Isn't this just mini-CSS?
See ['## What Gemstyle is not'](/README.md#What-Gemstyle-is-not) in the Gemstyle guide

## Doesn't this violate the user autonomy principle? / What about accessibility (dyslexia fonts, contrast, etc.)?
Style lines never override a client's accessibility settings. The client can ignore the author's styling, as can the user's disabling/overriding in the client's settings. If a user has selected to use a dyslexia-friendly font in the client, the client ought to follow that setting and ignore `~ family:`.

The option being made available to users increases user autonomy.

## Isn't this a protocol extension? Doesn't this break the non-extensibility principle?
Solderpunk and the Gemtext developers could theoretically incorporate Style lines into Gemtext as a native footer, but this would break their non-extensibility principle; I have no expectation for them to do this and I'd be surprised if they did, as they've been broadly opposed to official format extensions.

Rather than demanding that the official file format be changed, this community proposal seeks only adoption from clients and authors.

## Why embed a Style line in `.gmi` instead of linking to an external `.gmi.style` file?
External style files would require extra TLS handshakes and network round-trips for each page load (frequently resulting in `51 NOT FOUND` responses), and would require server-side configuration and extension of Gemini protocol's metadata to prevent these extra fetches from happening every single time.

An embedded Style line preserves Gemini's single-request-per-page design and works on any server, at the expense of a single Text line of clutter on non-adopting clients.

## What happens if I put a `.gmi.style` on my capsule? Will it affect my `.gmi` files?
Nope: no interaction. Gemini protocol is built for "a single file from a single server" requests.

You can serve a `.gmi.style` on your capsule as its own file, if you want. If a client reads it as a text/plain file or as a text/gemstyle, it'll just look like a bunch of Gemstyle Style lines. If it tries to read it as text/gemini, it might interpret the very last line as a Gemtext Style line.

## What MIME type does `.gmi.style` use?
Ideally, text/gemstyle. However, because many static servers and hosting platforms default unknown extensions to text/plain, it'll likely be read as text/plain in practice.

## Do `~ direction: top-bottom` and `~ direction: bottom-top` mean vertical writing (e.g. Tategaki, Tagbanwa)?
Yes.

## Do clients need to support vertical writing? 
No.

## Why only 3- and 4-character hex codes?
The intent is to mirror Gemini's simplicity of implementation principle. #RGB and #RGBA are sufficent hints to get across what the author's going for. A GUI client can implement the author's colour hint to its chosen 6- or 8-digit precision, and a CLI client can round it to its nearest 256 ANSI colour. Clients can ignore the alpha hex if they don't want to deal with colour transparency.

## How does this interact with existing per-domain theming in Lagrange, GemiNaut, Geopard?
See ['# Client requirements and recommendations'](/gemtext-style-line-specification.md#Client-requirements-and-recommendations) in the Gemtext Style line specification

## Is it okay to write a Style line containing keys that only some clients will understand/use?
Yes: that's the difference between a stylesheet and a stylehint. The client/protocol should be able to use only the keys and values relevant to them and ignore the keys and values that aren't.

## Can I implement Style lines and/or Gemstyle so that it works for other `.gmi`-using protocols (e.g. Spartan, Guppy, Mercury, Titan, Misfin, Scroll)? Can I use the `.gmi.style` file format for a different purpose?
Sure! Just follow the licences.

## Can a `.gmi.style` file contain anything dangerous?
The reference parser validates all keys and values against a closed whitelist, so clients whose parsers follow the reference parser will ignore any malformed line. The most dangerous thing you might get is:
``` I can't stop you from doing this, but please don't
~ light-back-color: #F00
~ light-font-color: #0F0
```
or
``` ...who hurt you?
~ light-back-color: #FFF
~ light-font-color: #FFF0
```
If any author _actually_ does something like this, just go into your client's settings and disable author styling for their page/capsule. 

## I believe that Gemini shouldn't have author styling.
Gemstyle isn't for you: it's for those who believe it should. Either use a client that ignores or hides Gemtext style lines, or disable it in a client that does.

## I believe that Gemini should be styled. What can I do?
Here are my recommendations:
* Make your own `.gmi.style` files, run it through gemstyle_minifyunminify.py, and paste it as a Gemtext Style line as the final line of your `.gmi` page(s).
* Ask your client(s) developers to recognise the Gemtext Style line, and Gemstyle (in whole or in part).

## Links

- [The Gemstyle guide](/README.md)
- [The Gemtext Style line specification](/gemtext-style-line/gemtext-style-line-specification.md)
- [The Gemstyle specification](/gemstyle/gemstyle-specification.md)
- [A Gemstyle file example](/gemstyle/examples/gemstyle-example.gmi.style)
- [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
- [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)

© 2026 Evdog. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en).
