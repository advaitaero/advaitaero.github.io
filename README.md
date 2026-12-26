# Advait.aero

My personal website: plain HTML pages, one stylesheet and one small script, `viewer.js`, which shows a clicked picture or video large with an X to close it. There is nothing to install or build.

## Preview it

```
python3 preview.py
```

Then open http://localhost:8000. Only this computer can see it. Save a file and refresh the browser to see the change.

## Edit it

| Tab | File |
| --- | --- |
| Intro | `index.html` |
| Courses | `courses.html` |
| Research | `research.html` |
| Projects | `projects.html` |

Text in [square brackets] is a placeholder. To list what is left to fill in:

```
grep -rn --include='*.html' '\[' .
```

Colors and the main sizes are at the top of `style.css`. On a wide screen each block is laid out by its order: the title and the grey line under it on the left, the text beside them, and pictures and videos below across the whole width. On a phone it all becomes one column. The tabs are written out in every page, so a change to them has to be made in each file.

**Add a project.** In `projects.html`, copy one block from `<article>` to `</article>` and change the text.

**Add a course.** In `courses.html`, copy an `<li>` line, or a whole `<section>` for a new term. The newest term comes first.

**Change the highlights on Intro.** They are in `index.html`, in rows of one video and two upright pictures, or of two wide pictures. Each links to its project by the name in that project's `<article id="...">` in `projects.html`.

**Start the blog.** It's hidden until it has a first post. Copy `blog/first-post.html` to a new name in `blog/`, change the text, title and date, and put it in the list in `blog.html` instead of the sample. Then add `<a href="blog.html">Blog</a>` below the Projects tab in the four other pages, and delete the blog lines from `.gitignore`, which keep it from being uploaded.

**Add a picture.** Put it in `images/`, then copy a `<figure>` block with an `<img>` in it from `projects.html` and change the names. Pictures and videos inside one `<div class="media">` line up at the same height by themselves. Upright pictures need nothing else; for a wide one, write its width divided by its height, like `<figure style="--shape: 1.5">`. For a screenshot or plot with a white background, add `class="screenshot"` to dim it a little. Shrink phone photos to about 1200 pixels wide so the page loads quickly, and remove the location they may record (in Windows: right-click, Properties, Details, Remove Properties). In a blog post, start the addresses with `../images/`.

**Change an equation.** Each one is an image set in LaTeX, with its source next to it in `data-latex`. Changing that text doesn't change the image: ask Claude to set it again, or save an SVG from any LaTeX tool.

**Add a video.** Put an MP4 in `videos/` with a picture of its first frame next to it, then copy a `<figure>` block with a `<video>` in it from `projects.html` and change the names. Videos start by themselves. Browsers allow that only without sound, so keep the word `muted`; a click opens the video large with its sound. GitHub refuses files over 100 MB.

Some things in this folder stay on this computer and are never uploaded: `originals/` holds the pictures, videos and notes as they were before being prepared for the site, `CLAUDE.md` and `.claude/` hold instructions for Claude chats that work on it, and `blog.html` and `blog/` hold a sample post until there is a real one.

## Publish it

GitHub Pages shows the `main` branch at https://advaitaero.github.io. Every upload to `main` changes the site within about ten minutes.
