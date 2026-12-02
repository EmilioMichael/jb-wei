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

## Ask JB: Cloudflare AI, no database

The chat uses one Cloudflare Worker with Workers AI (`@cf/meta/llama-3.1-8b-instruct-fp8-fast`). Keep the account on Workers Free to stay within the free allowance; exhausted quotas fall back to prepared answers. No database, chat archive, owner login, or automatic memory writes are included.

### Deploy the agent

1. Run `npm install`, then `npm run agent:login`. Complete Cloudflare's browser sign-in on your own device. Never copy credentials into this repository or chat.
2. Run `npm run agent:check` and `npm run agent:deploy`. Wrangler prints a `https://jb-wei-agent.<your-subdomain>.workers.dev` URL.
3. In GitHub repository **Settings → Secrets and variables → Actions → Variables**, create `PUBLIC_CHAT_API_URL` with that URL plus `/chat`. This is a public URL, not a secret. Re-run the Pages workflow so Astro embeds it.
4. For local development, copy `.env.example` to `.env`, set the same URL, and restart `npm run dev`. Leave the value empty to use prepared answers. For local Worker development, run `npm run agent:dev` and use its `/chat` URL. AI binding calls may consume your Cloudflare allowance.

Wrangler stores your local login outside this repository. The Worker accesses AI through its binding, without a browser API token. `.env*`, `.dev.vars*`, `.wrangler`, and generated knowledge are ignored. Never use a `PUBLIC_` variable for credentials. No Cloudflare deployment credentials are required in GitHub for this local-deployment workflow.

### Personality and lasting knowledge

- Edit `agent/personality.md` for voice, examples, and boundaries.
- Edit `agent/about-jb.md` for approved résumé/background updates.
- Add reviewed, dated public memories to `agent/memories.md`. Never add private information to these files or the public repository.
- Published Markdown projects are read automatically by `npm run agent:prepare`. Drafts with `published: false` are excluded. Only selected public project fields and body text are included, not image metadata or WordPress IDs.
- After any knowledge change, run **`npm run agent:deploy`** to refresh the Worker. Website-only deployment does not refresh the Worker's bundled knowledge. Redeploy the website as usual for project page changes.

“Remember this” only produces an unverified draft for manual review. It is not a password or owner mode, and cannot save data. Anyone can request a draft. Conversations live only in page memory and reset on reload or Clear chat; the most recent four exchanges accompany a question. Messages are processed by Cloudflare and its service policies apply. We do not enable Worker request logs or store conversations ourselves.

### Limits and verification

`npm run test:agent` tests validation, CORS, context, rate limits, and provider failures. `npm run agent:check` validates the deploy bundle without publishing it. These checks do not certify real-model answer quality; test education, project follow-ups, unknown personal details, and memory drafts after deployment.

The Worker accepts only configured origins, caps questions at 500 characters, bounds the request size/history and output, and uses Cloudflare rate limit bindings (10 requests/minute per IP and 60/minute overall per Cloudflare location). IP limits may affect visitors sharing a network. Limits are approximate, not a global spending cap; CORS is not authentication and cannot stop non-browser clients. The Cloudflare Free allowance remains the final quota boundary. Update ALLOWED_ORIGINS in worker/wrangler.jsonc if the website's origin changes. All retrieved knowledge is public; model instructions are not a privacy boundary.
