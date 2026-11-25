// @ts-check
import { defineConfig, fontProviders } from 'astro/config';
import { satteri } from '@astrojs/markdown-satteri';

export default defineConfig({
    site: 'https://helmholtzai-consultants-munich.github.io',
    base: 'helmholtz-ai-agentic-demonstrations',
    markdown: {
        processor: satteri({ features: { smartPunctuation: false } }),
    },
    fonts: [
        {
            provider: fontProviders.local(),
            name: 'Hermann',
            cssVariable: '--font-heading',
            fallbacks: ['Arial', 'sans-serif'],
            options: {
                variants: [{ src: ['./src/assets/fonts/Hermann-Bold.otf'], weight: 700, style: 'normal' }],
            },
        },
        {
            provider: fontProviders.local(),
            name: 'Helmholtz Halvar',
            cssVariable: '--font-body',
            fallbacks: ['Arial', 'sans-serif'],
            options: {
                variants: [{ src: ['./src/assets/fonts/HelmholtzHalvarMittel-Rg.otf'], weight: 400, style: 'normal' }],
            },
        },
    ],
});
