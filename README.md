# Agentic AI projects from Helmholtz AI

Our catalog of agentic projects. All actual website content is in `src/content/` as Markdown and YAML.
Usually, to add a project you do not need to write any code.

![Screenshot of the website](website.png)

## To run the website

```bash
npm install
npm run dev
```

Open http://localhost:4321/helmholtz-ai-agentic-demonstrations/.

If you want to build the website (bundle CSS and JS):

```bash
npm run build
```

This puts the finished website in `dist/`. 

## Add a project

Make a folder in `src/content/projects/` with an `index.md`. Put any images that you will use in the project description next to the `index.md`.

```
src/content/projects/my-project/
├── index.md
└── screenshot.png
```

`index.md`:

```markdown
---
title: My Project               # the slide title
name: My Project                # on the card and the project page
summary: One sentence on what it does.
cluster: workflows              # "education", "knowledge", "workflows" or "applications"
order: 7                        # position within the area 
teams: [health]                 # earth, energy, health, information, matter
consultants: [jane-doe]         # optional, will generate a consultant card
collaborators: [some-group]     # optional, will generate a collaborator card
link:                           # optional button to try it out
  url: https://example.org
  label: Open My Project
images:                         # optional
  - src: ./screenshot.png
    alt: What the screenshot shows
card:
  image: ./screenshot.png       # or `phrase: Some words` instead of an image. Please always use the phrase if you don't have an image
---

Here, you can put all the text and markdown you want, which is then rendered on the page.
```

If the name of your project is too long for the card, add `short: My Proj`. You can crop thumbnails by adding `crop: [0.1, 0, 0.1, 0.3]` under `card` (how much to cut off left, top, right, bottom). For QR codes and logos, add `small: true` to the image.

## Add a consultant

It is not necessary, but it might help to add the responsible consultant.  `src/content/people/jane-doe.yaml`, with the photo next to it:

```yaml
name: Jane Doe
role: AI Consultant
team: health
photo: ./jane-doe.jpg           # optional, without it you get initials
```

Then put `jane-doe` in a project's `consultants`.

## Add a collaborator

`src/content/collaborators/some-group.yaml`:

```yaml
name: Some Group
description: One line on what the group does.
url: https://example.org        # optional
photo: ./some-group.jpg         # optional
```

Then put `some-group` in a project's `collaborators`.

## Everything else

- Areas: `src/content/clusters/`
- Teams: `src/content/teams/`
- The agentic stack page: `src/content/stack.yaml`

## Before you push
Check:
```bash
npm run build
```

If a team, consultant or collaborator ID is misspelled, the build stops, which is why you should build before you push.
