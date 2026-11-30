# Jiabin Wei — personal portfolio

Astro + TypeScript static portfolio for GitHub Pages. Home, About, searchable Projects, and individual project pages.

## Development

```sh
npm install
npm run dev
npm run build
```

Open the printed local URL with `/jb-wei/`. `npm run build` checks TypeScript and content schemas before generating `dist/`.

## Manage projects

Edit or add Markdown files in `src/content/projects/`. The filename becomes the URL slug. Frontmatter is validated at build time:

- `title`, `description`, `category`, `tags`, `year`: card content. Categories: Product, Research, Human Food (Art).
- `published: false`: hide from all listings and omit the detail page.
- `featured: true`: show on Home.
- `featuredOrder`: homepage order, lowest first.
- `projectOrder`: independent Projects page order, lowest first.
- `visual`: city, novus, novel, mind, or research (illustrative typographic covers).
- Optional `cover`: path relative to public/, e.g. `images/my-project.jpg`.
- Optional `link`: full URL to a live project.
- Optional `gallery`: list of `{src, alt, caption}` objects for project images. Paths are relative to public/. Art projects use a photo-gallery layout.
- Optional `wordpressId`: local provenance for a migrated WordPress entry.

Write the case study below the frontmatter. To remove from Home only, set featured to false. Delete a file to remove the project entirely. Content changes publish after pushing to main when Pages is configured. There is no admin UI in this version.

## Ask JB

The initial chatbot uses deterministic prepared answers in `src/lib/knowledge.ts`. It is clearly labeled as a preview, runs locally in the browser, and sends no chat data to a server. It is not yet generative AI. A future Cloudflare Worker can supply model-backed answers without exposing credentials in client code. Keep the prepared-answer path as an availability fallback.

## Content provenance and remaining migration

About-page facts come from the supplied Jiabin Wei résumé; project summaries come from the Citystory, AI_feed_assistant, and novelist-plugin repository READMEs. mind+ and the Land publication are résumé-sourced. No adoption or outcome metrics are inferred from source code. Citystory and Novus each include three real UI captures. CityWiki uses local sample records and its fallback map. Novus includes its public landing page plus local sample-data board and detail views. Screenshots were captured on 2026-11-30; browser chrome was cropped out and images were optimized. Earlier concept SVGs remain available but are no longer displayed; Novel workflow uses a documentation-based process diagram; green-premiums uses editorial art without encoded research results. These SVGs are editable and reproducible with `python3 scripts/create-project-visuals.py`. mind+ uses its original WordPress interface screenshot. All ten projects have a cover and detail-page visuals.

Selected WordPress content is now imported: Negoia (1882), SecurePix (1846), Disaster Simulacra (1830), SmartCourt (673), and City Corners, a new six-photo edit of Photography (363). Original post tags are preserved for the four AI projects and added to mind+ (1685). Photography had no original tags; its three tags are new editorial labels. Historical claims and proposed features remain distinguished from current availability. Fifteen selected images are optimized to WebP; original files remain untouched. The rest of the WordPress archive has not yet been imported. Keep the SQL and usr/ archive local and ignored; only selected public content should be copied into the site. Personal hobbies and dreams remain unanswered until supplied.

## GitHub Pages

The workflow builds on pushes to main. In repository Settings → Pages, select GitHub Actions as the source. The configured destination is https://emiliomichael.github.io/jb-wei/ . No deployment is performed merely by building locally.

If changing the repository name or using a custom domain, update site/base in astro.config.mjs. All internal paths use the shared base-path helper.
