import { getCollection } from 'astro:content';
import { url } from './url';

// The clusters in order, each with its projects in order.
export async function getPortfolio() {
  const clusters = (await getCollection('clusters')).sort((a, b) => a.data.order - b.data.order);
  const projects = await getCollection('projects');
  return clusters.map((cluster) => ({
    cluster,
    projects: projects.filter((p) => p.data.cluster.id === cluster.id).sort((a, b) => a.data.order - b.data.order),
  }));
}

type Link = { href: string; name: string };

// Previous and next page like in the slide deck: overview, each cluster followed by its projects, and round again.
export async function getNeighbours(path: string): Promise<{ prev?: Link; next?: Link }> {
  const pages = [{ path: '/', name: 'Overview' }];
  for (const { cluster, projects } of await getPortfolio()) {
    pages.push({ path: `/${cluster.id}`, name: cluster.data.name });
    pages.push(...projects.map((p) => ({ path: `/${cluster.id}/${p.id}`, name: p.data.short ?? p.data.name })));
  }
  const i = pages.findIndex((page) => page.path === path);
  if (i < 0) return {};
  const link = ({ path, name }: { path: string; name: string }) => ({ href: url(path), name });
  return { prev: link(pages.at(i - 1)!), next: link(pages[(i + 1) % pages.length]) };
}
