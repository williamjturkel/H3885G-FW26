# Sources

[Back to course home](<../>)

## The course collection

All semester we use sources about the personal computer dated from 1975 to 1985, drawn from the [Internet Archive](https://archive.org). The collection includes:

- **Magazines and newsletters**, such as *Popular Electronics*, *BYTE*, *PC Magazine* and the Homebrew Computer Club newsletter
- **Manuals and product literature**, such as technical references, brochures and product sheets
- **Advertisements**, in print and on TV
- **Radio and TV**, such as *Computer Chronicles* and *The Famous Computer Cafe*, many with machine-made transcripts

Each week's lesson and each assignment uses a small part of the collection.

## Where to find the files

The files are in a **private Google Drive folder** shared with everyone enrolled in the course. You can open it once I have your Gmail address (see [Tools and setup](<../Tools>)).

- Course sources folder: **[link posted on OWL]**
- Source index spreadsheet: **[link posted on OWL]**

The index spreadsheet lists every item with its title, date, type, and a link to the original on the Internet Archive.

**Please do not repost these files anywhere public.** The Internet Archive makes them available to read, but that does not give us permission to redistribute them. If you need to point someone to a source, link to the original on the Internet Archive.

### For instructors and self-learners reusing this course

Because the course does not redistribute copyrighted scans or recordings in this public repository, you can rebuild the exact same local source folders directly from the Internet Archive using the zero-copyright manifest and Python script in this folder (standard library only, polite rate-limiting):

```bash
python3 Sources/fetch_sources.py --slice wk01-03 --dest ./H3885G-FW26-Sources
```

Pass `--slice all` to fetch Weeks 1–3 and the Assignment 1 source slices, or `--dry-run` to preview without downloading. See [sources_manifest.json](<./sources_manifest.json>) and [fetch_sources.py](<./fetch_sources.py>).

## File names and citing

Every file is named by its **Internet Archive identifier**, the unique name that appears in the item's web address. For example:

- `https://archive.org/details/hcc0101` has the identifier `hcc0101`, and its OCR text is `hcc0101.txt`
- `https://archive.org/details/byte-magazine-1975-09` has the identifier `byte-magazine-1975-09`

Because identifiers are unique, you and the AI tools you use can always say exactly which source a claim came from. When you cite a source in this course, use its identifier plus a page number or a timestamp, like this:

> `[hcc0101, p. 1]` or `[1984_1984_Apple_a.mp4, 0:52]`

A practical detail about page numbers: on the Internet Archive, web addresses end in a **scan number** like `/page/n33`, which counts from the first scanned image (`n0`) and often differs from the printed page number on the magazine page. Use the **printed page number** (`p. 36`) when one is visible, and the **scan number** (`n33`) when pages are unnumbered. In claim ledgers, include the scan number or direct `/page/nNN` link so any reader can jump straight to the right page.

## Kinds of file you will meet

| Kind | What it is | Watch out for |
|---|---|---|
| Page images and scanned PDFs | Pictures of the original pages | The real authority, but large and slow, and AI can misread them |
| OCR text (`.txt`) | Text a computer extracted from the page images | Small and easy to give to AI, but full of errors: wrong letters, jumbled columns, ads mixed into articles |
| Audio and video | Recordings of radio shows, TV episodes and ads | Free Gemini takes short clips (about 5 min video / 10 min audio); Google AI Studio handles much longer recordings |
| Transcripts | Machine-made text of what was said | Often wrong in ways that sound plausible |

Part of what this course teaches is that **OCR text and transcripts are sources with their own errors**, not neutral copies of the original. When it matters, check against the page image or the recording.
