export function url(path: string): string { // prepends the base url to a path
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  return `${base}${path}`;
}