# Tools and Setup

[Back to course home](<../>)

Everything in this course is free. Every in-class activity and every individual assignment is designed to run **entirely in a web browser** on the free tier of Google's tools, with no paid subscription and no local software installation required.

If you already pay for an AI subscription, or if members of your team install free local tools on their own laptops for a team assignment, that is fine—but paid tools and local installations are never required or expected for class or individual work.

## Before the first class

1. **Get a personal Google account (Gmail)**, if you do not have one. Your Western account is a Microsoft account and does not work with Google's Gemini tools. Make a new one at [accounts.google.com](https://accounts.google.com/signup) if you like, and keep it for this course.
2. **Send me the Gmail address you will use**, as described in the OWL announcement for the course. I use it to share the course's source collection with you. You will not be able to open the course sources until I have it.
3. **Sign in to each of these with that Google account** and check that they open:
   - [Gemini](https://gemini.google.com)
   - [Gemini Notebook](https://notebook.google.com)
   - [Google AI Studio](https://aistudio.google.com)
   - [Google Colab](https://colab.research.google.com)
4. **Check that you can sign in to Microsoft Teams** with your Western account. You will use it for teamwork.
5. **Bring a laptop** to every class. A Chromebook, Mac, Windows or Linux laptop all work because every in-class tool runs in the browser. A tablet works for some activities but not all. A phone is not enough.

## The core browser tools

### Gemini

[gemini.google.com](https://gemini.google.com). Google's general-purpose AI chat. You type (or paste) a prompt and it answers. On the free tier you can attach files, images, short audio and short video, and you also have access to **Gems** (reusable custom-instructed assistants), **Canvas** (a side-by-side workspace for editing Markdown, documents and small live prototypes) and **Deep Research** (multi-step web research reports, which consume your usage quota quickly).

When you use Gemini in class, note which **mode** or **model** it says it is using (for example "Fast" or "Thinking"). People sitting next to each other sometimes get different answers simply because they are in different modes. That is worth knowing.

### Gemini Notebook

[notebook.google.com](https://notebook.google.com) (formerly called NotebookLM; the old address redirects here). You make a notebook, add sources to it (files, links, or files straight from Google Drive), and ask questions. It answers from your sources and shows citations you can click to see the passage it used. It can also generate Study Guides, Reports, Mind Maps, Audio Overviews and Video Overviews—all of which still need to be checked against the sources. We use it from Week 2 onward to "ground" AI answers in a specific set of sources.

> **Adding files from our shared Drive folder:** Click **Add sources > Drive**, switch to the **Shared with me** tab, and open **`H3885G-FW26 Sources`**. All `.txt` files, `.csv` files and Google Sheets import directly from there. Video files (`.mp4`) and `.json` manifests do not appear in the Drive picker: if you need an `.mp4` in Gemini Notebook (or Gemini), download it to your laptop first and upload it locally (Notebook imports `.mp4` as an audio source). If you download the whole folder as a zip, use the `.csv` index rather than the converted `.xlsx` file (and rename any `.json` file to `.txt` if you ever want to upload it).

### Google AI Studio

[aistudio.google.com](https://aistudio.google.com). Google's browser-based builder workspace for Gemini. Unlike the regular Gemini chat app, free-tier AI Studio offers a **~1-million-token context window**, explicit **system instructions**, **structured JSON output**, native handling of long audio/video and large PDFs, **Build mode** for prototyping small interactive web apps, and **free Gemini API keys** (no credit card required). We use it from Block 2 onward.

> **Privacy note:** Content sent through the **free tier of Google AI Studio or a free Gemini API key** may be reviewed by humans and used by Google to improve its products. That is fine for our published 1975–85 historical sources, but **never paste personal, private or confidential information** into free-tier AI Studio.

### Google Colab

[colab.research.google.com](https://colab.research.google.com). Free browser-based Python notebooks that connect directly to Google Drive, with a built-in **Data Science Agent** that plans, writes, runs and debugs code from plain-English specifications. We use Colab in Blocks 3 and 4 to analyze full multi-year corpora (such as 124 issues of *BYTE*) and run structured research pipelines without installing anything on your computer. You do not need any programming background.

### Microsoft Teams

For working with your team on assignments (see [How the course works](<../Course>)). Use your Western account.

### OWL

For announcements, team lists, assignment submission and grades.

## Optional local tools (for team assignments)

Every team assignment can be completed 100% in the browser using the tools above. However, in the **team portion** of assignments—especially in Blocks 3 and 4—teams are welcome to pool resources across teammates' computers. For example, teammates with a Mac, Windows or Linux laptop can optionally install **Google Antigravity** ([antigravity.google](https://antigravity.google)), Google's agentic workspace and CLI, which offers a **$0 individual free tier** (with a weekly quota and optional free AI Studio API key) for running local agents over folders of source files. Local installation is never assumed or required for in-class activities or individual assignments.

## Keep a record of what you try

Make a folder in your own Google Drive called something like `H3885G-FW26`, and a subfolder for each week (`Wk01`, `Wk02`, ...). In each class, keep one notes document in that week's folder. Paste in the prompts you tried, the answers you got (or screenshots), and a line about what worked or went wrong.

This takes a minute or two per activity and pays off later. The assignments do not repeat the class activities, but they use the same skills, and it is much easier to do well when you can look back at what actually worked.

## Free tier limits

Free AI tools have limits on how much you can send them, and these change often. Roughly, as of this term:

- **Gemini (chat app):** holds about 32,000 tokens (~50 pages of text) in mind at once, accepts up to 10 files per prompt, and caps clips at about 5 minutes of video or 10 minutes of audio. Usage runs on a rolling 5-hour compute budget (heavier features like Deep Research drain it faster). Long documents can get cut off or summarized without warning.
- **Gemini Notebook:** handles up to 100 notebooks, 50 sources per notebook, and up to 500,000 words or 200 MB per source, using retrieval to pull relevant passages.
- **Google AI Studio:** offers roughly a **1-million-token context window** and handles much longer audio/video recordings and large PDFs, governed by per-minute and per-day rate limits.
- **Google Colab:** free browser Python runtimes with Google Drive access and the built-in Data Science Agent, subject to periodic usage and idle-timeout limits.
- **Full scanned magazine PDFs** (often 300–400 MB) are still too large for free chat and notebook tools. That is why the course collection includes the OCR text versions alongside links to the Internet Archive page images.

We will run into these limits on purpose in class, so you know what they look like and which tool fits which job.
