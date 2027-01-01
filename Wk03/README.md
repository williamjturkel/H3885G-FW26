# Wk 03. Verification

[Back to course home](<../>)

You have seen AI invent facts, and you have seen that sources and citations help but do not guarantee anything. Today you learn to check AI output properly, one claim at a time, and to say exactly how sure you are. By the end of class you should be able to:

- break a piece of AI writing into single claims that can each be checked
- check each claim on the **verification ladder**
- label each claim with one of **four statuses**
- treat OCR text and machine transcripts as sources that make their own mistakes
- explain why AI can draft a check but a person has to sign it off

| Time | What we do |
|---|---|
| 0-8 | Opening: the verification ladder and the four statuses |
| 8-33 | Cycle 1. Claim by claim |
| 33-55 | Cycle 2. Three transcripts |
| 55-80 | Cycle 3. Puzzles |
| 80-100 | Cycle 4. Can AI check AI? |
| 100-110 | Debrief, and Assignment 1 |

You need your **`Altair` notebook** from last week. If you do not have one, make it now: open [Gemini Notebook](https://notebook.google.com), create a notebook called `Altair`, and add these four files from the course sources folder: `197501-popular-electronics_altair.txt`, `hcc0101.txt`, `hcc0201.txt` and `byte-magazine-1975-09.txt`.

# Opening: The Verification Ladder (8 Min)

To check a claim, climb the ladder one rung at a time. Stop at the first rung where the claim fails.

1. **The source exists.** Is there really such a document, article, page or recording?
2. **The source says it.** Does the source actually say what the claim says, on the page or at the timestamp given?
3. **The source is reliable on this point.** Was it in a position to know? Is this an ad, a rumour, a later recollection, an OCR error?
4. **Another source agrees.** Does an independent source say the same thing?

Every claim you check gets one of four statuses:

| Status | Meaning |
|---|---|
| **Verified** | You saw it on the page or heard it in the recording. You give the page or timestamp. |
| **Corrected** | The claim was wrong. You give the correct version and where you found it. |
| **Unsupported** | Nothing in the sources confirms or denies it. |
| **Contested** | The sources disagree, or the evidence is mixed. You give both sides. |

**Unsupported is an honest and useful answer.** The worst result in this course is a claim marked Verified that turns out to be wrong.

## Pointing to the page

A good check says exactly where the evidence is. On the Internet Archive, open the item, go to the page, and copy the web address from your browser. It ends in a **scan number** like `/page/n3`, which counts from the first scanned image (`n0`) and often differs from the **printed page number** on the page itself. In your prose, cite the printed page number when visible (`[hcc0101, p. 1]`) or the scan number when unnumbered (`[hcc0101, n3]`). In a claim table, record the printed page and the scan number (or full `/page/nNN` link) so anyone can jump straight to the exact image.

# Cycle 1. Claim by Claim (25 Min)

## Try it

In your `Altair` notebook, ask:

```
Write a 200-word briefing on the Altair 8800 and the early Homebrew Computer Club, for a reader who knows nothing about them.
```

Copy the briefing. Start a **new chat** in Gemini, paste this prompt, then paste the briefing after it:

```
Split the text below into a numbered table of single factual claims. One claim per row, with no opinions. Columns: number, claim.

[paste the briefing here]
```

## Check it

Work with a neighbour. One of you checks the **odd-numbered** claims and the other checks the **even-numbered** ones. Each of you checks at least five.

For each claim, climb the ladder, using the page images on the Internet Archive as the final word. Record your results in a table like this one:

```
| No. | Claim | Status | Where (identifier, page) | Note |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
| 5 |  |  |  |  |
```

(In Google Docs, use **Edit > Paste from Markdown** to turn it into a real table.)

## Compare with your neighbours

- How many of your claims were Verified? How many were not?
- Did Gemini's table split the briefing into truly single claims, or did some rows bundle two facts together? Why does that matter?
- Did you and your partner disagree about any status?

Keep your table. You need it in Cycle 4.

# Cycle 2. Three Transcripts (22 Min)

Audio and video reach us through **transcripts**, and most transcripts today are made by machine. A transcript is a source in its own right, with its own errors.

The source is Apple's famous "1984" TV ad, which introduced the Macintosh. It is about one minute long.

- Internet Archive: [1984_1984_Apple_a.mp4](https://archive.org/details/1984_1984_Apple_a.mp4)
- Course folder: `1984_1984_Apple_a.mp4` (the video) and `1984_1984_Apple_a_transcript.txt` (the Internet Archive's machine transcript)

## Try it

Make three versions of what is said in the ad:

1. **The machine transcript.** Open `1984_1984_Apple_a_transcript.txt`.
2. **A Gemini transcript.** Download `1984_1984_Apple_a.mp4` from the course folder to your laptop first (video `.mp4` files are hidden in Google's Drive file picker), start a new chat in Gemini, upload the downloaded video file, and paste this prompt:

```
Transcribe every word spoken in this video, exactly as spoken. Put each new speaker or new sentence on its own line. Mark anything you cannot hear clearly as [unclear].
```

3. **Your own ears.** Watch the ad on the Internet Archive, with sound, at least twice. Write down what you hear, especially any phrase where the first two versions disagree.

## Check it

Put the three versions side by side.

- Where do they disagree? Which version is right in each case, and how do you know?
- Did either machine version produce a phrase that *sounds* plausible but is wrong?
- Is the last line of the ad right in both machine versions?

## Compare with your neighbours

- Did everyone hear the same thing?
- If you had only the machine transcript, which errors would you have missed?

# Cycle 3. Puzzles (25 Min)

Some questions cannot be settled by finding one fact on one page. Pick your puzzle by the month you were born:

| Born in | Your puzzle |
|---|---|
| January to June | P1. The date puzzle |
| July to December | P2. The Ted Nelson puzzle |

## P1. The date puzzle

Bill Gates's "Open Letter to Hobbyists" appears in the Homebrew newsletter, vol. 2 no. 1 ([hcc0201](https://archive.org/details/hcc0201), course folder `hcc0201.txt`). Look at the date on the newsletter and the date on the letter.

Ask Gemini (or your notebook):

```
Bill Gates's "Open Letter to Hobbyists" appears in an issue of the Homebrew Computer Club newsletter. Compare the date printed on the newsletter with the date on the letter. Explain how both dates could be correct, and what evidence would settle the question.
```

## P2. The Ted Nelson puzzle

The Internet Archive has a recording of Ted Nelson speaking at a 1976 computer festival ([TedNelsonSpeech](https://archive.org/details/TedNelsonSpeech)). Read the **description** on the item's page. It makes a claim about Steve Jobs and the Apple II.

Ask Gemini (or your notebook):

```
The Internet Archive description of a 1976 Ted Nelson speech says that Steve Jobs urged Nelson to see the Apple II at the festival. Who probably wrote this description, and when? How would we check whether the claim is true? Is it more likely false, or just unsupported?
```

## Check it

AI will give you a confident explanation. Your job is to **judge** it.

- Which parts of the explanation are supported by the sources in front of you, and which are guesses?
- What evidence would actually settle the question? Can you find any of it?
- Which status would you give the claim: Verified, Corrected, Unsupported or Contested?

## Compare with your neighbours

Find someone who had the other puzzle and explain yours to them in two minutes. What do the two puzzles have in common?

# Cycle 4. Can AI Check AI? (20 Min)

You have checked your claims by hand. Now let AI do the same check, and compare.

## Try it

Go back to your `Altair` notebook. Paste this prompt, then paste the numbered claims table from Cycle 1:

```
For each claim below, say whether the sources support it, contradict it, or do not mention it. Quote the exact words you relied on, and name the source.

[paste the numbered claims table here]
```

## Check it

Put the AI's verdicts next to your own from Cycle 1.

- Where did the AI say "supported" for a claim you found wrong or unsupported?
- Where did it say "contradicted" or "not mentioned" for a claim you verified?
- Check two or three of its quotes. Are they really in the sources?

## Compare with your neighbours

- Overall, would you trust the AI's check on its own? On which kinds of claims was it reliable, and on which was it not?
- AI was much faster than you. How could you use that speed without giving up your own judgement?

# Debrief, and Assignment 1 (10 Min)

## What to take away

- **AI can draft verification, but a person signs it off.** You are accountable for every claim you hand in.
- **Unsupported is an honest answer.** A wrong "Verified" is the worst outcome.
- **OCR text and machine transcripts are sources with their own errors.** When it matters, go back to the page or the recording.
- **Check claims one at a time, and say where the evidence is.** A status without a page or timestamp is just an opinion.

## Assignment 1

Assignment 1 is released today, and your team is announced on OWL. The full details are on OWL. All assignment work happens outside class, and it is due the night before Week 5.

# Any questions?
