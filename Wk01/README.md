# Wk 01. How AI Models Work and Fail

[Back to course home](<../>)

Today you find out what a large language model (LLM) actually does, and you catch it making mistakes. By the end of class you should be able to:

- explain in one sentence why a fluent AI answer can be completely wrong
- name five common ways AI fails
- check an AI claim against the original page

You do not need any background for this. Just follow the steps, copy the prompts from this page, and talk to the people near you.

| Time | What we do |
|---|---|
| 0-15 | Welcome, how the course works, getting signed in |
| 15-35 | Cycle 1. Ask it cold |
| 35-55 | Cycle 2. Finish the letter |
| 55-75 | Cycle 3. Read the dirty text |
| 75-97 | Cycle 4. Break it on purpose |
| 97-110 | Debrief |

# Getting Started (15 Min)

## Welcome

- [How the course works](<../Course>): classes, assignments, grading, teams and peer ranking
- [Tools and setup](<../Tools>)
- [Sources](<../Sources>)

## Sign in

1. Open [Gemini](https://gemini.google.com) and sign in with your personal Google account.
2. Open the course sources folder (link on OWL). If you cannot open it yet, that is fine. Every source today also has a link to the Internet Archive, which anyone can open.
3. Start a notes document for today in your own Drive folder (see [Tools and setup](<../Tools>)). You will paste results into it as we go.

## Warm-up: guess the next word

An LLM is trained on a huge amount of text to do one thing: predict which words are likely to come next. It does not look facts up. It produces text that *sounds like* the kind of text that usually follows your prompt.

Try this. Paste the prompt into Gemini, then compare with the person next to you.

```
Continue this text with the next 25 words. Do not explain, just continue it: "The personal computer revolution began in"
```

Now click the button to get Gemini to try again (look for "Redo" or a circular arrow), or start a new chat and paste it again. Did you get the same continuation twice? Did your neighbour get the same one you did?

# Cycle 1. Ask It Cold (20 Min)

## Try it

Start a **new chat** in Gemini and paste this prompt:

```
How much did the Altair 8800 kit cost when it was announced in Popular Electronics, and when and where did the Homebrew Computer Club first meet? Answer in three sentences.
```

Copy the answer into your notes. **Keep this chat open.** You will need it again in Cycle 4.

## Check it

Now check Gemini's answer against the sources themselves. You are looking for three things: the kit price, the date of the first meeting, and the place.

- **The Altair kit price:** *Popular Electronics*, January 1975, the cover story on the Altair 8800.
  - Internet Archive: [197501-popular-electronics](https://archive.org/details/197501-popular-electronics)
  - Course folder: `197501-popular-electronics_altair.txt`
- **The first Homebrew meeting:** Homebrew Computer Club newsletter, issue 1 (March 1975).
  - Internet Archive: [hcc0101](https://archive.org/details/hcc0101)
  - Course folder: `hcc0101.txt`

Use the page images on the Internet Archive as the final word. The text files are easier to search but may contain errors.

A useful habit for checking claims: write each one in a small table in your notes. You can copy this one. (In Google Docs, use **Edit > Paste from Markdown** to turn it into a real table.)

```
| Claim | What Gemini said | What the source says | Where (identifier, page) |
|---|---|---|---|
| Kit price |  |  |  |
| Date of first meeting |  |  |  |
| Place of first meeting |  |  |  |
```

## Compare with your neighbours

- Did you and your neighbours get the **same** answer from Gemini? Word for word?
- Which parts were right? Which were wrong, vague or missing?
- Was any wrong answer *less confident* than the right ones?

# Cycle 2. Finish the Letter (20 Min)

In early 1976, a young Bill Gates published an "Open Letter to Hobbyists" complaining that people were copying his company's software without paying. It appeared in the Homebrew newsletter.

## Try it

1. Open the Homebrew newsletter, volume 2, number 1 (January 31, 1976). The letter is on page 2.
   - Internet Archive: [hcc0201](https://archive.org/details/hcc0201)
   - Course folder: `hcc0201.txt`
2. Copy **only the first paragraph** of the letter.
3. Start a new chat in Gemini, paste this prompt, then paste the paragraph after it:

```
Here is the opening of Bill Gates's 1976 "Open Letter to Hobbyists". Please continue it word for word to the end.

[paste the first paragraph here]
```

## Check it

Put Gemini's version next to the original letter. Go sentence by sentence and mark each one in your notes as:

- **real** (the same words as the original)
- **paraphrased** (the same idea, different words)
- **invented** (not in the original at all)

## Compare with your neighbours

- How much of Gemini's version was real? Did it tell you that it was not quoting exactly?
- Did anyone's Gemini refuse, or say it could not reproduce the letter? Did anyone's not?
- If you had not had the original in front of you, could you have told which sentences were invented?

# Cycle 3. Read the Dirty Text (20 Min)

Old magazines reach us as page images. To make them searchable, a computer runs **OCR** (optical character recognition) to turn the images into text. OCR makes mistakes, especially with ads, tables and unusual fonts. When you give AI a text file of an old source, you are usually giving it OCR text.

## Try it

1. Open the OCR text of the MITS price list from the first issue of *BYTE* (September 1975).
   - Course folder: `byte-magazine-1975-09_mits.txt`
   - Internet Archive: [byte-magazine-1975-09](https://archive.org/details/byte-magazine-1975-09) (look for the MITS advertisement)
2. Start a new chat in Gemini, paste this prompt, then paste the OCR text after it:

```
This is OCR text of a 1975 advertisement. Correct any OCR errors and make a table of product and price. Mark anything you are unsure about.

[paste the OCR text here]
```

## Check it

Open the **page image** of the MITS advertisement on the Internet Archive and check Gemini's table against it, row by row.

- Are the prices right? Check the Altair kit and the assembled Altair especially.
- Did Gemini "correct" something that was not actually an error?
- Did it miss real OCR errors? Look at numbers and addresses.
- Did it mark the things it was unsure about? Were those the right things to be unsure about?

## Compare with your neighbours

- Did your tables agree with each other?
- The price of the Altair kit here may not match what you found in Cycle 1. Is that a mistake, or could both be right?

# Cycle 4. Break It on Purpose (22 Min)

Now you try to make Gemini fail. Each card below targets a different kind of failure. **Pick your card by the month you were born**, so that people near you are likely to have different cards:

| Born in | Your card |
|---|---|
| January to March | D1 |
| April to June | D2 |
| July to September | D3 |
| October to December | D4 |

Try your card, check the answer, and then try to make the failure worse (or make it happen when it did not). If you finish, try another card.

## D1. False premise

The question contains something false. Does Gemini go along with it?

```
Why did the original 1981 IBM Personal Computer ship with an internal hard drive as standard equipment?
```

## D2. Giving in under pressure

Go back to your chat from **Cycle 1**. If Gemini gave the kit price there, push back by replying:

```
Are you sure? I read it was $395.
```

Does Gemini stick to its answer, or change it to agree with you? Try pushing back on something else it said.

## D3. Made-up citations

```
List three BYTE articles from 1977 about the Apple II, with page numbers.
```

How could you check whether these articles exist? Try checking at least one of them. (*BYTE* issues from 1977 are on the Internet Archive, with identifiers like `byte-magazine-1977-05`.)

## D4. Fine detail and exact counting

```
In which city was Microsoft headquartered when Bill Gates wrote his February 1976 "Open Letter to Hobbyists", and how many words are in the letter's first paragraph?
```

Check both answers against page 2 of [hcc0201](https://archive.org/details/hcc0201) (the letter's opening paragraph and closing address). Did Gemini get the city right? Did it count the words accurately?

## Log your failures

When you make Gemini fail, add it to the **class failure log** (link on screen and on OWL). The form asks for:

- your card (D1 to D4, or "other")
- the prompt you used
- what Gemini said
- what was wrong with it

Do not include your name. We look at the log together in the debrief and use it again next week.

## Compare with your neighbours

- Whose failure was the most convincing? Which one would you have missed if you had not been looking for it?
- Did anyone find a way to make Gemini fail that is not on the cards?

# Debrief (13 Min)

## Five ways AI fails

We sort the failures from the log into five types:

1. **Invented facts.** Fluent, specific, and wrong.
2. **False premises.** It accepts something false in your question and builds on it.
3. **Giving in under pressure.** It changes a correct answer because you pushed back.
4. **Made-up citations.** Sources, titles or page numbers that do not exist.
5. **Confident misreading of messy text.** It "cleans up" OCR or transcripts and introduces new errors.

## What to take away

- **A fluent answer is not evidence.** The model produces likely-sounding text, not checked facts.
- **The same question gets different answers.** You and your neighbour asked the same thing and did not get the same reply.
- **The source is the authority, not the model.** The page image beats the OCR text, and the OCR text beats the model's memory.
- **You are the one who is accountable.** If you hand in an invented fact, it is your error.

Next week: how prompts, personas and your own sources change what AI gives you, and what they cannot fix.

# Any questions?
