import { defineCollection, reference } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const clusters = defineCollection({
    loader: glob({pattern: "*.yaml", base: "./src/content/clusters"}),
    schema: z.object({
        name: z.string(),
        short: z.string(),
        order: z.number(),
        color: z.string(),
    }),
});

// left, top, right, bottom: share of the image cut off on each side
const crop = z.tuple([z.number(), z.number(), z.number(), z.number()]);

const projects = defineCollection({
    loader: glob({pattern: "*/index.md", base: "./src/content/projects"}),
    schema: ({ image }) => z.object({
        title: z.string(),
        name: z.string(),
        short: z.string().optional(),
        cluster: reference('clusters'),
        order: z.number(),
        slides: z.array(z.number()),
        teams: z.array(reference('teams')),
        consultants: z.array(reference('people')).default([]),
        images: z.array(z.object({
            src: image(),
            alt: z.string().default(''),
            crop: crop.optional(),
            small: z.boolean().default(false),  // QR codes and logos
        })).default([]),
        card: z.union([
            z.object({ phrase: z.string() }),   // entries without a screenshot
            z.object({ image: image(), crop: crop.optional(), light: z.boolean().default(false) }),
        ]),
    }),
});

const teams = defineCollection({
    loader: glob({pattern: "*.yaml", base: "./src/content/teams"}),
    schema: z.object({
        name: z.string(),
        center: z.string(),
        url: z.url(),
    }),
});

const people = defineCollection({
    loader: glob({pattern: "*.yaml", base: "./src/content/people"}),
    schema: ({ image }) => z.object({
        name: z.string(),
        role: z.string(),
        team: reference('teams'),
        photo: image().optional(),
    }),
});

export const collections = { clusters, projects, teams, people };
