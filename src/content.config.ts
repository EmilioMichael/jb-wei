import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';
const projects = defineCollection({loader: glob({pattern: '**/*.md', base: './src/content/projects'}), schema: z.object({
 title: z.string(), description: z.string(), category: z.enum(['Product','Research','Human Food (Art)']), tags: z.array(z.string()),
 published: z.boolean().default(true), featured: z.boolean().default(false), featuredOrder: z.number().default(99), projectOrder: z.number().default(99),
 wordpressId: z.number().optional(),
 gallery: z.array(z.object({src: z.string(), alt: z.string(), caption: z.string().optional()})).default([]),
 year: z.string(), visual: z.enum(['city','novus','novel','mind','research']).default('research'), cover: z.string().optional(), link: z.url().optional()
})});
export const collections = { projects };
