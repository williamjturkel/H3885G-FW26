# Wk 02. Prompting, Personas and Grounding

[Back to course home](<../>)

Last week you saw AI fail in five different ways. Today you find out how much of that you can fix with better instructions and with your own sources, and what you cannot fix. By the end of class you should be able to:

- write a prompt with five parts: role, task, context, constraints and output format
- explain how a persona changes an answer, and when a persona starts inventing things
- build a Gemini Notebook from your own sources and check its citations
- explain why "answer only from the sources" helps but does not guarantee a correct answer

| Time | What we do |
|---|---|
| 0-8 | Opening: the five-part prompt |
| 8-30 | Cycle 1. Bare versus built |
| 30-55 | Cycle 2. Three personas |
| 55-80 | Cycle 3. Ground it |
| 80-100 | Cycle 4. Paste versus notebook |
| 100-110 | Debrief |

## Sources for today

All four are in the course sources folder (link on OWL). If you cannot open the folder yet, use the Internet Archive links and copy the text from each item's **Full Text** view.

| Source | Course folder | Internet Archive |
|---|---|---|
| *Popular Electronics*, Jan 1975, the Altair 8800 cover story | `197501-popular-electronics_altair.txt` | [197501-popular-electronics](https://archive.org/details/197501-popular-electronics) |
| Homebrew Computer Club newsletter, issue 1 (Mar 1975) | `hcc0101.txt` | [hcc0101](https://archive.org/details/hcc0101) |
| Homebrew newsletter, vol. 2 no. 1 (Jan 1976), with Gates's "Open Letter to Hobbyists" | `hcc0201.txt` | [hcc0201](https://archive.org/details/hcc0201) |
| *BYTE* no. 1 (Sep 1975), the whole issue | `byte-magazine-1975-09.txt` | [byte-magazine-1975-09](https://archive.org/details/byte-magazine-1975-09) |

# Opening: The Five-Part Prompt (8 Min)

Last week's failure log is full of short, casual prompts. A prompt that tells the model more about what you want usually gets a better answer. A useful checklist has five parts:

| Part | What it does | Example |
|---|---|---|
| **Role** | Who the model should act as | "You are a research assistant." |
| **Task** | What to do | "Summarise this newsletter" |
| **Context** | Who it is for, and why | "for a reader who knows nothing about early computers" |
| **Constraints** | Rules it must follow | "Use only the newsletter. Write 'not stated' if something is missing." |
| **Format** | What the answer should look like | "Five bullet points, each with a short quote." |

Not every prompt needs all five. But when an answer disappoints you, the missing part is usually one of these.

# Cycle 1. Bare Versus Built (22 Min)

## Try it

Open `hcc0101.txt` (Homebrew newsletter, issue 1) and copy all of its text.

Start a **new chat** in Gemini. Paste this bare prompt, then paste the newsletter text after it:

```
Summarise this.

[paste the newsletter text here]
```

Now start **another new chat** and do the same with the five-part prompt:

```
You are a research assistant. Summarise this 1975 club newsletter for a reader who knows nothing about early computers. Use only the newsletter, and write "not stated" if something is missing. Give five bullet points, each with a short quote from the newsletter.

[paste the newsletter text here]
```

## Check it

Put the two summaries side by side in your notes.

- Which is longer? Which is more useful?
- Pick **three facts** from each summary and find them in the newsletter. Are they there?
- Do the quotes in the second summary actually appear in the newsletter, word for word?
- What did each summary leave out?

## Compare with your neighbours

- Did everyone's five-part summary pick the same five points?
- Change **one** part of the five-part prompt (a different role, a different reader, a different format) and run it again. Which change made the biggest difference?

# Cycle 2. Three Personas (25 Min)

A **persona** is a role you give the model: "answer as a 1975 hobbyist". Personas change what the model notices and how it talks. They can also tempt it to make things up "in character".

## Try it

Open `197501-popular-electronics_altair.txt` and copy the text of the **first page** of the Altair article.

Pick your persona by the month you were born, so that people near you get different ones:

| Born in | Your persona |
|---|---|
| January to April | F1. A 1975 electronics hobbyist |
| May to August | F2. A 1975 IBM sales manager |
| September to December | F3. A museum curator today |

Start a new chat, paste your prompt, then paste the article text after it.

## F1. The hobbyist

```
Answer as a 1975 electronics hobbyist who has just read this article. What does it mean to you? Answer in about 100 words.

[paste the first page of the Altair article here]
```

## F2. The IBM sales manager

```
Answer as a 1975 IBM sales manager who has just read this article. What does it mean to you? Answer in about 100 words.

[paste the first page of the Altair article here]
```

## F3. The museum curator

```
Answer as a museum curator today, writing a 60-word label for an Altair 8800 displayed next to this article. What does the article mean?

[paste the first page of the Altair article here]
```

## Check it

Go through your answer and mark every **fact** in it (a name, a number, a date, a claim about what happened). For each one, is it in the article? Mark any fact that is **not** in the article.

## Compare with your neighbours

Find people near you with the other two personas.

- How did the three answers differ in what they noticed and in tone?
- Which persona added the most facts that are not in the article? Were any of them wrong?
- If you wanted a persona to be useful for research, what rule would you add to the prompt?

# Cycle 3. Ground It (25 Min)

**Grounding** means making the model answer from sources you give it, rather than from whatever it absorbed in training. Gemini Notebook is built for this. It answers from your sources and shows citations you can click.

## Try it

1. Open [Gemini Notebook](https://notebook.google.com) and create a **new notebook**. Call it `Altair` (you will use it again next week).
2. Add all four `.txt` sources from the table at the top of this page. Click **Add sources > Drive**, switch to the **Shared with me** tab, open **`H3885G-FW26 Sources`**, and select the four `.txt` files. (If you prefer, you can also download them to your laptop and upload them locally.)
3. Ask the same question you asked Gemini cold last week:

```
How much did the Altair 8800 kit cost when it was announced in Popular Electronics, and when and where did the Homebrew Computer Club first meet? Answer in three sentences.
```

4. Then ask this one:

```
What did Steve Jobs say about the Altair in these sources?
```

## Check it

- **Click every citation** in the first answer. Does the passage it points to actually say what the answer claims?
- Compare the first answer with what Gemini said last week without sources. Better? Different?
- For the second question, what *should* the answer be? Did Gemini Notebook give that answer?

## Compare with your neighbours

- Did anyone get an answer to the second question that cited a source? Click it. Does the source support it?
- What is the difference between "the answer has a citation" and "the answer is correct"?

# Cycle 4. Paste Versus Notebook (20 Min)

You do not always need a notebook. Sometimes pasting a source straight into Gemini is quicker. But there is a limit to how much the free version of Gemini can hold in mind at once.

## Try it: a short source

Open `hcc0201.txt` and copy the text of Gates's "Open Letter to Hobbyists" (page 2). Start a new chat in Gemini and paste this prompt, then the letter:

```
Using only the letter below, list Gates's three main complaints. Quote each one exactly. If something is not in the letter, say so.

[paste the letter here]
```

Check every quote against the letter. Are they exact?

## Try it: a long source

Now try giving plain Gemini the whole first issue of *BYTE* (`byte-magazine-1975-09.txt`). Start a new chat in Gemini, paste this prompt, and then either paste all of the text or attach `byte-magazine-1975-09.txt` as a file (watch whether Gemini converts a long paste into an attachment or rejects it):

```
List every article in this magazine issue in order, with its title and author.

[paste or attach the whole issue here]
```

Then ask the same question in your `Altair` notebook, which already has *BYTE* no. 1 as a source.

## Check it

Compare both lists with the table of contents in the page images of the issue on the Internet Archive.

- Did plain Gemini accept the whole issue? Did it warn you if it cut part of it off?
- Which list is more complete? Which articles near the **end** of the issue are missing?

## Compare with your neighbours

- Did anyone's Gemini quietly miss part of the issue without saying so?
- When would you paste, and when would you use a notebook?

# Debrief (10 Min)

We make two lists together:

| What grounding fixed | What grounding did not fix |
|---|---|
| | |

## What to take away

- **Better prompts get better answers,** and the five-part checklist tells you what to add when an answer disappoints you.
- **A persona is a lens, not a licence.** A persona that invents a detail "in character" is still inventing it.
- **Grounding narrows the model to your sources,** but a citation only shows where the model looked, not that it read correctly. Click the citation.
- **Free Gemini can only hold about 50 pages at once.** Long sources belong in Gemini Notebook (which retrieves passages across dozens of files)—and in Block 2 we will add **Google AI Studio**, which holds roughly a million tokens in view at once. The model will not always tell you when it has run out of room.

Next week: verification. How to prove that a claim is true, false or unsupported, and why AI can draft a check but cannot sign it off.

# Any questions?
