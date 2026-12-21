# Gemstyle FAQ

## Isn't this just mini-CSS?
See ['## What Gemstyle is not'](gemstyle-guide.md#What-Gemstyle-is-not) in the Gemstyle guide

## Doesn't this violate the user autonomy principle? / What about accessibility (dyslexia fonts, contrast, etc.)?
Gemstyle never overrides a client's accessibility settings. The client can ignore the author's styling, and the user can disable/override it in the client's settings. If a user has set a dyslexia-friendly font, `~ family: serif` is ignored.

The option being made available to the user increases user autonomy.

## Why multiple requests? Doesn't that break the single-file principle?
It does. The page renders identically without the `.gmi.style` file. The follow-up request to the same server is optional. Doing so preserves:
* Non-extensibility of Gemtext,
* User autonomy,
* User privacy (zero third-party requests)
* Simplicity of implementation (zero overhead for minimalist clients).

Solderpunk and the Gemtext developers could solve this by incorporating Gemstyle into Gemtext as a native header, but this would break their non-extensibility principle; I have no expectation for them to do this, and I'd be surprised if they did.

## What if a `.gmi` file has no content (e.g. empty page) but has a `.gmi.style`?
A whole lot of nothing will get styled.

If the client can't first get the `.gmi`, then it won't ask for the `.gmi.style`.

## What if the `.gmi.style` file is missing, returns '51', or is malformed?
A whole lot of something won't get styled.

If a client can't find a `.gmi.style`, it renders an unstyled `.gmi`. If the `.gmi.style` has some malformed style lines, it ignores those lines.

## What MIME type does `.gmi.style` use?
Ideally, servers should serve `.gmi.style` files as text/gemstyle. However, because many static servers and hosting platforms default unknown extensions to text/plain, clients should also accept .gmi.style files as text/plain.

## Do `~ direction: top-bottom` and `~ direction: bottom-top` mean vertical writing (e.g. Tategaki, Tagbanwa)?
Yes.

## Why only 3- and 4-character hex codes?
The intent is to mirror the simplicity of implementation principle of Geminispace. #RGB and #RGBA are sufficent enough hints to get across what the author's going for. A GUI client can implement the author's colour hint to its chosen 6- or 8-digit precision, and a CLI client can round it to its nearest 256 ANSI colour.

## How does this interact with existing per-domain theming in Lagrange, GemiNaut, Geopard?
See ['### Client behaviour'](gemstyle-specification.md#Client-behaviour) in the Gemstyle specification

## Is it okay to ship a `.gmi.style` containing keys that only some clients will understand/use? Can other protocols that use `.gmi` (e.g. Spartan, Guppy, Mercury, Titan, Misfin, Scroll) use `.gmi.style`?
Yes: that's the difference between a stylesheet and a stylehint. The client/protocol should be able to use only the keys and values relevant to them and ignore the keys and values that aren't.

## Can a `.gmi.style` file contain anything dangerous?
All values are validated against a closed whitelist, so clients whose parsers follow the reference parser should simply ignore any malformed line. The most dangerous thing you might get is:
``` I can't stop you from doing this, but please don't
~ light-back-color: #F00
~ light-font-color: #0F0
```
or
``` ...who hurt you?
~ light-back-color: #FFF
~ light-font-color: #FFF0
```

## I believe that Gemini shouldn't be styled.
Gemstyle isn't for you: it's for those who believe it should. Either use a client that doesn't read `.gmi.style` files, or disable it in a client that does.

## I believe that Gemini should be styled. What can I do?
Here's my recommendations:
* add some `.gmi.style` files to your own capsule/site, and
* ask your client's developers to support the format, in whole or in part

## Links
- [The Gemstyle guide](gemstyle-guide)
- [The Gemstyle specification file](gemstyle-specification)
- [A Gemstyle file example](gemstyle-example)
- [A quick introduction to "gemtext" markup](https://geminiprotocol.net/docs/gemtext.gmi)
- [Gemtext specification](https://geminiprotocol.net/docs/gemtext-specification.gmi)
