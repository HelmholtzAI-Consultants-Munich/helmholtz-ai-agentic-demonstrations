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

// Previous and next page like in the slide deck: overview, each cluster followed by its projects, back to the overview.
export async function getNeighbours(path: string) {
  const pages = ['/'];
  for (const { cluster, projects } of await getPortfolio()) {
    pages.push(`/${cluster.id}`, ...projects.map((p) => `/${cluster.id}/${p.id}`));
  }
  pages.push('/');
  const i = pages.indexOf(path);
  return { prev: i > 0 ? url(pages[i - 1]) : undefined, next: url(pages[i + 1]) };
}
